import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from refresh import compare
from refresh_blocks import edition_date

class Comparison(unittest.TestCase):
    def test_cna_date_row_has_only_empty_columns_before_the_publisher_date(self):
        for blanks in (15, 16):
            self.assertEqual(edition_date([''] * blanks + ['2026-12-02'], 16), '2026-12-02')
        for invalid in ([''] * 16, [''] * 17 + ['2026-12-02'],
                        ['1'] + [''] * 14 + ['2026-12-02'], [''] * 15 + ['2026-02-30']):
            with self.assertRaises(ValueError):
                edition_date(invalid, 16)

    def test_add_remove_change_and_unchanged(self):
        old={'x':['1'],'y':['2'],'z':['3']}
        new={'x':['4'],'y':['2'],'a':['5']}
        result=compare(old,new,'2024-01-02','2024-01-04')
        self.assertEqual([row[2] for row in result],['a','x','z'])
        self.assertEqual(result[0][3],None)
        self.assertEqual(result[-1][4],None)
        self.assertEqual(compare(new,new,'a','b'),[])
