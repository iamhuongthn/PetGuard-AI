"""Rebuild final reports from the five official runs, without changing labels."""
from pathlib import Path
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RUNS=[('1dcc1b569fe5','Mixed floor'),('5d0653c6ce00','Dog on sofa'),('9af9a8ed549e','Human only'),('f5fd2edf9790','Cat on chair'),('f8e36061e29e','Multiple pets')]

def main():
    out=ROOT/'results/metrics'; rows=[]; runtime=[]; counts=[]; events=[]
    for rid,scenario in RUNS:
        run=ROOT/'results/runs'/rid
        cfg=json.loads((run/'zone_config.json').read_text()); meta=json.loads((run/'run_metadata.json').read_text()); s=meta['summary']
        labels=pd.read_csv(ROOT/'data'/f'zone_labels_reviewed_{rid}.csv',dtype={'video_id':str}); pred=pd.read_csv(run/'frame_predictions.csv'); ev=pd.read_csv(run/'events.csv')
        assert labels.video_id.eq(rid).all() and labels.source_sha256.eq(cfg['source_sha256']).all() and labels.frame_id.is_unique
        assert len(pred)==s['frames'] and len(ev)==s['events'] and pred.frame.is_unique
        manifest=json.loads((ROOT/'data/reviews'/rid/'review_manifest.json').read_text()); assert manifest['source_sha256']==cfg['source_sha256'] and manifest['polygon']==cfg['polygon']
        merged=labels.merge(pred[['frame','spatial_status','pet_count']],left_on='frame_id',right_on='frame',validate='one_to_one'); assert len(merged)==len(labels)==50
        a=merged.expected_zone_status; p=merged.spatial_status; assert a.isin(['SAFE','VIOLATION']).all() and p.isin(['SAFE','VIOLATION']).all()
        saved=pd.read_csv(out/f'metrics_{rid}_reviewed/evaluated_labels.csv'); assert saved.set_index('frame_id').predicted_zone_status.reindex(merged.frame_id).tolist()==p.tolist()
        tp=int(((a=='VIOLATION')&(p=='VIOLATION')).sum()); tn=int(((a=='SAFE')&(p=='SAFE')).sum()); fp=int(((a=='SAFE')&(p=='VIOLATION')).sum()); fn=int(((a=='VIOLATION')&(p=='SAFE')).sum())
        rows.append(dict(run_id=rid,scenario=scenario,samples=len(a),TP=tp,TN=tn,FP=fp,FN=fn,agreement=(tp+tn)/len(a),violation_recall=tp/(tp+fn) if tp+fn else None,false_violation_rate=fp/(fp+tn) if fp+tn else None,predicted_events=len(ev)))
        runtime.append(dict(run_id=rid,scenario=scenario,frames=len(pred),mean_ms=s['avg_ms'],p95_ms=s['p95_ms'],wall_seconds=s['wall_seconds'],fps=s['end_to_end_fps'],ultralytics=meta['environment']['packages']['ultralytics'],model_sha256=meta['model_sha256']))
        delta=merged.pet_count-merged.pet_count_ground_truth
        counts.append(dict(run_id=rid,scenario=scenario,samples=len(delta),exact=int((delta==0).sum()),under=int((delta<0).sum()),over=int((delta>0).sum()),exact_agreement=float((delta==0).mean())))
        events.append(dict(run_id=rid,scenario=scenario,predicted_events=len(ev),confirmation_frames=';'.join(map(str,ev.frame.tolist())),ground_truth_status='Pending full original footage review',event_precision=None,event_recall=None))
    df=pd.DataFrame(rows); df.to_csv(out/'final_scenario_comparison.csv',index=False,na_rep='N/A'); t=df[['TP','TN','FP','FN']].sum(); tp,tn,fp,fn=map(int,t); n=tp+tn+fp+fn
    pd.DataFrame([dict(samples=n,TP=tp,TN=tn,FP=fp,FN=fn,agreement=(tp+tn)/n,violation_recall=tp/(tp+fn),violation_precision=tp/(tp+fp),false_violation_rate=fp/(fp+tn),balanced_accuracy=(tp/(tp+fn)+tn/(tn+fp))/2,f1=2*tp/(2*tp+fp+fn))]).to_csv(out/'final_combined_metrics.csv',index=False)
    pd.DataFrame([[tn,fp],[fn,tp]],index=['SAFE','VIOLATION'],columns=['SAFE','VIOLATION']).rename_axis('Actual').to_csv(out/'final_confusion_matrix.csv')
    for name,records in [('final_runtime_performance',runtime),('final_detection_count_analysis',counts),('final_event_evaluation',events),('event_inventory',events)]: pd.DataFrame(records).to_csv(out/f'{name}.csv',index=False,na_rep='N/A')
    print(df.to_string(index=False))

if __name__=='__main__': main()
