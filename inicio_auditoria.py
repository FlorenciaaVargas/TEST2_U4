from pathlib import Path
import json, random, hashlib
import pandas as pd

ROOT = Path(__file__).resolve().parent
source = ROOT / 'datos_calidad_test09.csv'
df = pd.read_csv(source)

def refs(mask):
    return [dict(fila_datos=int(i)+1, linea_csv=int(i)+2,
                 beam_id=str(df.at[i,'beam_id']), case_id=str(df.at[i,'case_id']))
            for i in df.index[mask]]

def save(name, obj):
    (ROOT/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

masks = {'faltantes': df.isna().any(axis=1),
         'duplicados': df.duplicated(keep='first'),
         'geometria_invalida': df[['L_m','b_m','h_m']].le(0).any(axis=1),
         'unidad_invalida': ~df.unidad_delta.isin(['m','mm'])}
reject = pd.DataFrame(masks).any(axis=1)
clean = df.loc[~reject].copy()
convert = ~reject & df.unidad_delta.eq('m')
clean['delta_mm'] = clean.delta_valor * clean.unidad_delta.map({'m':1000,'mm':1})
clean = clean.drop(columns=['delta_valor','unidad_delta'])
assert not clean.isna().any().any()
assert not clean.duplicated().any()
assert not clean.duplicated(['beam_id','case_id']).any()
assert clean[['L_m','b_m','h_m']].gt(0).all().all()
assert len(clean)+int(reject.sum())==len(df)
clean.to_csv(ROOT/'datos_limpios.csv',index=False,float_format='%.15g')
report = {'sha256_original':hashlib.sha256(source.read_bytes()).hexdigest(),
 'filas_originales':len(df),'filas_finales':len(clean),'vigas_originales':df.beam_id.nunique(),'vigas_finales':clean.beam_id.nunique(),
 'faltantes_por_columna':df.isna().sum().to_dict(), 'unidades_originales':df.unidad_delta.value_counts().to_dict(),
 'diagnostico':{k:{'conteo':int(v.sum()),'filas':refs(v)} for k,v in masks.items()},
 'filas_rechazadas':int(reject.sum()),'detalle_rechazos':[dict(r,motivos=[k for k,v in masks.items() if v.iloc[r['fila_datos']-1]]) for r in refs(reject)],
 'unidades_reconvertidas':int(convert.sum()),'conversiones':[dict(r,valor_original=float(df.at[r['fila_datos']-1,'delta_valor']),delta_mm=float(clean.at[r['fila_datos']-1,'delta_mm'])) for r in refs(convert)],
 'despues':{'faltantes':int(clean.isna().sum().sum()),'duplicados':int(clean.duplicated().sum()),'geometria_invalida':int(clean[['L_m','b_m','h_m']].le(0).any(axis=1).sum()),'unidades':{'mm':len(clean)}},
 'politica':{'faltantes':'Excluir fila completa; sin imputación','duplicados':'Conservar primera copia exacta','geometria':'Excluir dimensiones no positivas','unidad':'m x 1000; mm x 1; desconocida se excluye'},
 'unidades_salida':{'L_m':'m','b_m':'m','h_m':'m','E_Pa':'Pa','P_N':'N','nu':'adimensional','delta_mm':'mm'}}
save('reporte_calidad.json',report)
ids=sorted(clean.beam_id.unique()); random.Random(42).shuffle(ids)
n=len(ids); a=round(n*.6); b=round(n*.2)
parts={'train':sorted(ids[:a]),'validation':sorted(ids[a:a+b]),'test':sorted(ids[a+b:])}
sets=[set(v) for v in parts.values()]
assert all(sets[i].isdisjoint(sets[j]) for i in range(3) for j in range(i+1,3))
assert set.union(*sets)==set(clean.beam_id)
save('particiones.json',dict(parts,semilla=42,unidad='beam_id',conteos={k:{'vigas':len(v),'filas':int(clean.beam_id.isin(v).sum())} for k,v in parts.items()},intersecciones={'train_validation':[], 'train_test':[], 'validation_test':[]}))
print(len(df),len(clean),parts)
