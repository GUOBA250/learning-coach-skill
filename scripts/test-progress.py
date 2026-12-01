import sys
sys.dont_write_bytecode = True
import importlib.util
import datetime as dt
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('progress_checker', ROOT/'skill/learning-coach/scripts/check_progress.py')
coach=importlib.util.module_from_spec(spec);spec.loader.exec_module(coach)

def make_row(ident, score='1', state='待冷测', group=None, due='待核'):
    return dict(zip(coach.REQUIRED,[ident,'fixture','已讲',state,score,'待核',due,'不适用',group or ident,'hook','fixture evidence']))

def write_table(path, rows):
    text=coach.START+'\n| '+' | '.join(coach.REQUIRED)+' |\n| '+' | '.join(['---']*len(coach.REQUIRED))+' |\n'
    for row in rows:text+='| '+' | '.join(row[k] for k in coach.REQUIRED)+' |\n'
    path.write_text(text+coach.END+'\n',encoding='utf-8')

class ProgressTests(unittest.TestCase):
    def audit(self, bb, project=(), algorithms=()):
        with tempfile.TemporaryDirectory(prefix='coach-progress-') as tmp:
            root=Path(tmp)
            for name, rows in zip(coach.FILES,[bb,project,algorithms]):write_table(root/name,rows)
            before={p.name:p.read_bytes() for p in root.iterdir()}
            result=coach.audit(root,dt.date(2026,11,12))
            self.assertEqual(before,{p.name:p.read_bytes() for p in root.iterdir()})
            return result
    def test_deduplicates_inventory_and_separates_unknown_scores(self):
        r=self.audit([make_row('a',group='g'),make_row('b','-','临时过','g'),make_row('c','-','待核')])
        self.assertEqual(r['明确0或1分库存键数'],1)
        self.assertEqual(r['含临时过去重后待处理键数'],1)
        self.assertEqual(len(r['评分或验收待核']),1)
        self.assertEqual(r['errors'],[])
        self.assertEqual(len(r['warnings']),1)
    def test_detects_duplicate_ids_across_ledgers(self):
        r=self.audit([make_row('same')],[make_row('same')])
        self.assertTrue(any('重复' in e for e in r['errors']))
    def test_dates_and_unknowns_are_not_invented(self):
        r=self.audit([make_row('overdue',due='2026-11-05'),make_row('unknown'),make_row('tomorrow',due='2026-11-13')])
        self.assertEqual([x['ID'] for x in r['逾期或今日到期']],['overdue'])
        self.assertEqual([x['ID'] for x in r['明日明确到期']],['tomorrow'])
        self.assertIn('unknown',r['下次日期待核'])
    def test_capacity_separates_overdue_today_future_and_unscheduled(self):
        result = self.audit([
            make_row('old-a', group='old', due='2026-11-08'),
            make_row('old-b', group='old', due='2026-11-09'),
            make_row('today', due='2026-11-12'),
            make_row('next', due='2026-11-13'),
            make_row('pending', due='待排'),
            make_row('unknown'),
            make_row('excluded', due='不适用'),
        ])
        capacity = result['复习容量依据']
        self.assertEqual(capacity['已逾期库存键数'], 1)
        self.assertEqual(capacity['今日到期库存键数'], 1)
        self.assertEqual(capacity['未来各日到期库存键数'], {'2026-11-13': 1})
        self.assertEqual(result['下次日期待排'], ['pending'])
        self.assertEqual(result['下次日期待核'], ['unknown'])
        self.assertEqual(result['errors'], [])

    def test_invalid_date_does_not_hide_other_valid_due_records(self):
        result = self.audit([
            make_row('valid', due='2026-11-12'),
            make_row('malformed', due='2026-99-01'),
        ])
        self.assertEqual(result['复习容量依据']['今日到期库存键数'], 1)
        self.assertEqual([row['ID'] for row in result['逾期或今日到期']], ['valid'])
        self.assertEqual(len(result['errors']), 1)

    def test_invalid_and_future_dates_fail(self):
        row=make_row('future');row['最近冷测']='2026-11-20'
        r=self.audit([row,make_row('bad',due='2026-99-99')])
        self.assertEqual(len(r['errors']),2)
    def test_algorithms_are_not_scored_or_counted_as_inventory(self):
        row=make_row('LC-1','-','待复默');row['循环']='是'
        r=self.audit([],algorithms=[row])
        self.assertEqual(r['明确0或1分库存键数'],0)
        self.assertEqual(len(r['算法在循环']),1)
        row['原评分']='2'
        self.assertTrue(self.audit([],algorithms=[row])['errors'])

    def test_algorithm_queue_rejects_invalid_or_conflicting_flags(self):
        for flag, message in [('是 否', '非法循环值'), ('否', '待复默')]:
            with self.subTest(flag=flag):
                row = make_row('LC-pending', '-', '待复默')
                row['循环'] = flag
                result = self.audit([], algorithms=[row])
                self.assertTrue(any(message in error for error in result['errors']))

    def test_reopened_and_unassessed_algorithms_keep_recorded_dates(self):
        reopened = make_row('LC-reopened', '-', '历史通过', due='2026-11-14')
        reopened['循环'] = '是'
        unopened = make_row('LC-taught', '-', '未验收', due='2026-11-13')
        unopened['循环'] = '待开工'
        unknown = make_row('LC-legacy', '-', '待核')
        unknown['循环'] = '待核'
        undated = make_row('LC-pending', '-', '待复默')
        undated['循环'] = '是'
        result = self.audit([], algorithms=[reopened, unopened, unknown, undated])
        self.assertEqual(result['errors'], [])
        self.assertEqual([(r['ID'], r['复测日期']) for r in result['算法在循环']],
                         [('LC-reopened', '2026-11-14'), ('LC-pending', '待核')])
        self.assertEqual([(r['ID'], r['复测日期']) for r in result['算法已讲未验收']],
                         [('LC-taught', '2026-11-13')])
        self.assertEqual(result['明日明确到期'], [])

if __name__=='__main__':unittest.main()
