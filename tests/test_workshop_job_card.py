import importlib.util,unittest
from pathlib import Path
s=importlib.util.spec_from_file_location('x',Path(__file__).parents[1]/'src/workshop_job_card.py');x=importlib.util.module_from_spec(s);s.loader.exec_module(x)
class T(unittest.TestCase):
 def test_quote(self): self.assertEqual(x.quote({'job_id':'1','labor':10,'parts':[{'price':5,'qty':2}]})['total'],20)
if __name__=='__main__':unittest.main()
