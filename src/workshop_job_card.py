import argparse,json
from pathlib import Path
VALID={'received','diagnosing','waiting_parts','ready'}
def quote(job): return {'job_id':job['job_id'],'parts_total':round(sum(float(p['price'])*int(p['qty']) for p in job.get('parts',[])),2),'labor_total':float(job.get('labor',0)),'total':round(sum(float(p['price'])*int(p['qty']) for p in job.get('parts',[]))+float(job.get('labor',0)),2)}
def transition(job,status):
 if status not in VALID:raise ValueError('Недопустимый статус')
 return {**job,'status':status}
def main():
 p=argparse.ArgumentParser();p.add_argument('quote');p.add_argument('file',type=Path);x=p.parse_args();print(json.dumps(quote(json.loads(x.file.read_text(encoding='utf-8'))),ensure_ascii=False))
if __name__=='__main__':main()
