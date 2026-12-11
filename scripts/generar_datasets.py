"""Ejecutar: python generar_datasets.py RUTA_CSV_ORIGINALES [RUTA_SALIDA]. Requiere pandas y numpy."""
import sys, calendar
from pathlib import Path
import pandas as pd, numpy as np
rng=np.random.default_rng(41692)
src=Path(sys.argv[1]); out=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent/'CSV'; out.mkdir(parents=True,exist_ok=True)
def read(n): return pd.read_csv(src/(n+'.csv'),dtype=str)
def save(n,d):
    cols=read(n).columns; assert set(d.columns)==set(cols),n
    d[cols].to_csv(out/(n+'.csv'),index=False,encoding='utf-8-sig',float_format='%.2f')
months=pd.period_range('2024-01','2026-12',freq='M'); days=pd.date_range('2024-01-01','2026-12-31'); season=np.array([.92, .95,1.15,.92,1.0,.95,1.25,.94,.9,1.12,1.4,1.6]);
mar=read('catalogo_marcas').drop_duplicates('IdMarca').copy();mar['TipoMarca']=np.where(mar.IdMarca.eq('M01'),'Propia','Importada');save('catalogo_marcas',mar)
pr=read('catalogo_productos').drop_duplicates('IdProducto').copy();pr['IdMarca']=pr.IdMarca.replace('M99','M21');pr['Categoria']=pr.Categoria.replace('electrodomesticos','Electrodomesticos').fillna('Tecnologia');pr['Subcategoria']=pr.Subcategoria.str.strip().fillna('Accesorios');pr['NombreProducto']=pr.NombreProducto.fillna('Accesorio Apple (referencia simulada)');save('catalogo_productos',pr)
loc=read('locales_hiraoka');can=read('dim_canales');save('locales_hiraoka',loc);save('dim_canales',can)
pids=pr.IdProducto.to_numpy(); brands=pr.IdMarca.to_numpy(); stores=loc.IdTienda.to_numpy(); physical=stores[:5]; pidx={p:i for i,p in enumerate(pids)}; n=len(pids)
# Rangos de precios PEN inventados por subcategoria, con variacion por producto.
ranges={'Televisores':(499,5900),'Audio':(79,1800),'Climatizacion':(150,2300),'Cocina':(180,3000),'Electro Menor':(49,850),'Lavado':(699,3100),'Limpieza':(149,1400),'Refrigeracion':(699,4200),'Termas':(250,950),'Accesorios':(19,250),'Almacenamiento':(55,650),'Celulares':(350,4900),'Impresoras':(250,1500),'Laptops':(1200,5500),'Monitores':(350,1700),'Smart Home':(50,600),'Tablets':(300,2000),'Videojuegos':(150,2600),'Wearables':(99,1400)}
base=np.array([np.exp(rng.uniform(np.log(ranges[s][0]),np.log(ranges[s][1]))) for s in pr.Subcategoria]); base=np.maximum(19,np.round(base/5)*5-1)
# Costo desembarcado de referencia por unidad. Miray tiene margen esperado distinto, no garantizado.
ratio=np.clip(rng.normal(np.where(brands=='M01',.69,.76),.075),.48,.94); landed=base*ratio
pop=rng.lognormal(0,.7,n)*np.where(brands=='M01',2.2,1); pop/=pop.sum()
weights=np.asarray(season[days.month-1]*np.where(days.dayofweek>=5,1.20,1.0)*(1+.045*(days.year-2024))); weights/=weights.sum()
N=50000; vd=np.sort(rng.choice(days.to_numpy(),N,p=weights)); pi=rng.choice(n,N,p=pop); si=rng.choice(6,N,p=[.18,.17,.16,.14,.12,.23]); qty=rng.choice([1,2,3,4],N,p=[.87,.105,.02,.005]); yy=pd.DatetimeIndex(vd).year.to_numpy()
price=np.round(base[pi]*(1+.018*(yy-2024))*rng.uniform(.96,1.04,N),2); promo=rng.random(N)<np.where(np.isin(pd.DatetimeIndex(vd).month,[3,7,11,12]),.42,.22); disc=np.round(np.where(promo,qty*price*rng.uniform(.035,.22,N),0),2)
v=pd.DataFrame(dict(IdVenta=[f'V{30001+i}' for i in range(N)],FechaVenta=pd.to_datetime(vd).strftime('%Y-%m-%d'),IdProducto=pids[pi],IdTienda=stores[si],IdCanal=np.where(si==5,'C02','C01'),Cantidad=qty,PrecioUnitario=price,Descuento=disc));save('transacciones_ventas',v)
# Asignacion online a tiendas fisicas para despacho de existencias (solo regla de simulacion).
ful=si.copy();ful[si==5]=rng.choice(5,(si==5).sum(),p=[.26,.22,.20,.17,.15]); mi=(yy-2024)*12+pd.DatetimeIndex(vd).month.to_numpy()-1; sold=np.zeros((36,n,5),dtype=int);np.add.at(sold,(mi,pi,ful),qty)
# Proveedores originales validos, asignados por marca; los restantes se representan con un proveedor multimarcas sintetico.
prov=read('importaciones_costos').drop_duplicates('IdProveedor').set_index('IdProveedor'); mapping={'M01':'PROV10','M02':'PROV01','M03':'PROV02','M04':'PROV05','M05':'PROV04','M06':'PROV06','M07':'PROV03','M08':'PROV07','M09':'PROV08','M10':'PROV09'}
extra=set(rng.choice(n,200,replace=False)); receipts=np.zeros_like(sold); imp=[]
for j,p in enumerate(pids):
    provider=mapping.get(brands[j],'PROV11'); q=prov.loc[provider] if provider in prov.index else None; name=q.NombreProveedor if q is not None else 'Distribuidor multimarcas (simulado)'; country=q.PaisOrigen if q is not None else 'China'; currency=q.Moneda if q is not None else 'USD'
    for h in range(6):
        period=months[h*6:h*6+6]; demand=sold[h*6:h*6+6,j,:].sum(axis=0); total=max(6,int(round(demand.sum()*rng.uniform(.93,1.13))))
        splits=2 if j in extra and h==2 else 1
        for k in range(splits):
            units=total if splits==1 else (total//2 if k==0 else total-total//2); units=max(1,units)
            # Recepciones distribuidas por semestre; dos partidas en semestres seleccionados.
            rec_month=h*6+(int(rng.integers(0,6)) if splits==1 else (int(rng.integers(0,3)) if k==0 else int(rng.integers(3,6)))); rec=months[rec_month].start_time+pd.Timedelta(days=int(rng.integers(12,25))); duration=int(np.clip(rng.normal(20,6),7,42)); order=max(pd.Timestamp('2024-01-01'),rec-pd.Timedelta(days=duration)); promise=order+pd.Timedelta(days=int(rng.integers(19,32)))
            # Todos los importes monetarios en PEN; tipo de cambio PEN por unidad de moneda extranjera.
            fxbase={'USD':3.75,'EUR':4.08,'CNY':.52,'JPY':.025}[currency];fx=round(fxbase*(1+.025*np.sin((rec_month+1)*.52)+rng.normal(0,.012)),5)
            cost=landed[j]*units*(1+.018*(h//2))*(fx/fxbase)*rng.uniform(.94,1.06); flete=round(cost*rng.uniform(.025,.06),2); arancel=round(cost*rng.choice([0,.02,.04,.06]),2); seguro=round(cost*.008,2); merc=round(cost-flete-arancel-seguro,2); estim=round(cost*rng.uniform(.94,1.07),2)
            z=len(imp)+1;imp.append([f'IMP{z:05}',f'IMP-{order.year}-{z:05}',str(order.date()),str(promise.date()),str(rec.date()),p,provider,name,country,currency,units,merc,flete,arancel,seguro,f'{fx:.5f}',estim]); alloc=rng.multinomial(units,(demand+1)/(demand+1).sum()); receipts[rec_month,j,:]+=alloc
im=pd.DataFrame(imp,columns=read('importaciones_costos').columns);save('importaciones_costos',im)
# Inicial suficiente para cubrir el maximo deficit acumulado; no se crean stock negativos.
net=receipts-sold; init=np.maximum(0,-np.minimum.accumulate(np.cumsum(net,axis=0),axis=0).min(axis=0))+rng.integers(0,5,(n,5)); stock=init.copy(); last=np.full((n,5),np.datetime64('2023-12-15'),dtype='datetime64[D]'); sales_by_day={}
for i in range(N): sales_by_day[(int(mi[i]),int(pi[i]),int(ful[i]))]=np.datetime64(vd[i],'D')
inv=[]; inv_control=[]
for m,per in enumerate(months):
    stock=stock+net[m]; assert (stock>=0).all(); snap=np.datetime64(per.end_time.date(),'D');
    for j,p in enumerate(pids):
        for s,t in enumerate(physical):
            last[j,s]=sales_by_day.get((m,j,s),last[j,s]); age=int((snap-last[j,s])/np.timedelta64(1,'D')); available=int(stock[j,s]); planned=max(1,int(np.ceil((sold[max(0,m-2):m+1,j,s].mean()+1)*1.5))); system=available; actual=max(0,available+int(rng.choice([-2,-1,1,2]))) if rng.random()<.035 else available; storage=round(available*landed[j]*rng.uniform(.007,.013),2); inv.append([f'INV{len(inv)+1:06}',str(snap),p,t,available,planned,system,actual,age,storage]);
iv=pd.DataFrame(inv,columns=read('logistica_inventario').columns);save('logistica_inventario',iv)
# Despachos vinculados a 20 mil lineas distintas, priorizando ventas online; NumeroPedido conserva referencia a IdVenta.
valid=np.where(pd.DatetimeIndex(vd)<pd.Timestamp('2026-12-29'))[0]; dp=rng.choice(valid,20000,replace=False,p=(lambda w:w/w.sum())(np.where(si[valid]==5,2.5,1))); de=[]
for z,i in enumerate(sorted(dp),1):
    start=pd.Timestamp(vd[i])+pd.Timedelta(hours=int(rng.integers(8,19)),minutes=int(rng.integers(0,60))); hours=float(np.clip(rng.lognormal(np.log(19 if si[i]==5 else 12),.55),2,65));end=start+pd.Timedelta(minutes=int(hours*60));de.append([f'D{z:05}',f'PED-{v.IdVenta.iloc[i]}',start.strftime('%Y-%m-%d %H:%M:%S'),end.strftime('%Y-%m-%d %H:%M:%S'),stores[si[i]],v.IdCanal.iloc[i],int(qty[i])])
save('despachos_pedidos',pd.DataFrame(de,columns=read('despachos_pedidos').columns))
# 60 campañas de 25 dias; atribucion exclusiva de ventas elegibles del mismo dia y marca.
vdstr=v.FechaVenta.to_numpy(); netrev=qty*price-disc; eligible={}
for i in range(N): eligible.setdefault((vdstr[i],brands[pi[i]]),[]).append(i)
camp=[]; used=set(); channels=['Facebook','Instagram','Google Ads','TikTok','Email Marketing']; tags={3:'Campaña escolar',7:'Fiestas Patrias',11:'Cyber y Black Friday',12:'Navidad'}
for c,m in enumerate(list(range(36))+list(range(24)),1):
    per=months[m]; start=per.start_time; end=start+pd.Timedelta(days=24); b=str(rng.choice(['M01','M02','M03','M07','M08'],p=[.45,.2,.13,.12,.1])); ch=str(rng.choice(channels)); title=f'{tags.get(per.month,"Promocion mensual")} {per.year}-{per.month:02} {c:02}'
    for d in pd.date_range(start,end):
        day=str(d.date()); pool=[i for i in eligible.get((day,b),[]) if i not in used]; chosen=rng.choice(pool,size=int(rng.binomial(len(pool),.42)),replace=False) if pool else [];used.update(chosen); purchases=len(chosen); revenue=round(float(netrev[list(chosen)].sum()),2); clicks=max(purchases,int(rng.integers(25,220))); audience=int(rng.integers(4000,15001)); reach=int(audience*rng.uniform(.30,.85)); impressions=max(reach,clicks,int(reach*rng.uniform(1,1.7))); invest=round(clicks*rng.uniform(.8,2.9),2);camp.append([f'CD{len(camp)+1:05}',day,f'CAMP{c:03}',title,ch,'Digital',str(start.date()),str(end.date()),b,invest,revenue,impressions,clicks,purchases,reach,audience])
save('marketing_campanas',pd.DataFrame(camp,columns=read('marketing_campanas').columns))
# Encuestas independientes de compradores simulados (una respuesta por encuestado).
enc=[]
for z,i in enumerate(rng.choice(N,5000,replace=False),1):
    b=brands[pi[i]]; score=int(np.clip(np.rint(rng.normal(4.25 if b=='M01' else 4.05,.83)),1,5)); mention='SI' if rng.random()<(.7 if b=='M01' else .28) else 'NO';enc.append([f'R{z:05}',f'ENC-{z:05}',vdstr[i],b,stores[si[i]],score,mention])
save('encuestas_mercado',pd.DataFrame(enc,columns=read('encuestas_mercado').columns))
# Sistemas y areas originales; 36 snapshots para cada entidad.
sys=read('monitoreo_ti').query("IdSistema != 'SIS99'").drop_duplicates('IdSistema'); ti=[]
for m,per in enumerate(months):
    total=per.days_in_month*24
    for j,(_,s) in enumerate(sys.iterrows()):
        incident=int(rng.poisson(max(1,4-m*.055))); down=min(total,incident*rng.uniform(.6,2.8)); op=total-down; cost=round([15000,8000,9000,4500,6000][j]*(1-.035*(m//12))*rng.uniform(.93,1.07),2); users=int([120,80,60,35,25][j]*(1+.055*(m//12))); invest=round(rng.uniform(700,1800) if j==4 else 0,2); saving=round(invest*rng.uniform(1.1,1.9),2); records=int(rng.integers(3000,55000)); clean=int(records*np.clip(rng.normal(.95+.0009*m,.018),.85,.999)); integrated='SI' if j<3 or (j==3 and m>=13) or (j==4 and m>=22) else 'NO';ti.append([f'TIM{len(ti)+1:04}',str(per.end_time.date()),s.IdSistema,s.NombreSistema,s.TipoSistema,s.EsCritico,round(op,2),total,incident,round(down,2),cost,users,invest,saving,integrated,records,clean])
save('monitoreo_ti',pd.DataFrame(ti,columns=read('monitoreo_ti').columns))
areas=read('rrhh_personal').query("IdArea != 'A06'").drop_duplicates('IdArea'); hr=[]; head=np.array([8,25,15,6,7]); trained=np.array([3,10,5,2,4]);
for m,per in enumerate(months):
    for j,(_,a) in enumerate(areas.iterrows()):
        resign=int(rng.binomial(head[j],.008 if m>=18 else .012)); lost=int(rng.binomial(resign,trained[j]/head[j])); hired=resign+int(m in [12,24] and j in [1,2]); head[j]+=hired-resign; trained[j]=min(head[j],max(0,trained[j]-lost)+int(rng.random()<.40 and trained[j]<head[j])); hr.append([a.IdArea,a.NombreArea.strip(),a.ProcesoAsociado,str(per.end_time.date()),int(head[j]),int(trained[j]),resign])
save('rrhh_personal',pd.DataFrame(hr,columns=read('rrhh_personal').columns))
# Validaciones basicas antes de exportar el manifiesto.
expected={'catalogo_marcas':40,'catalogo_productos':300,'locales_hiraoka':6,'dim_canales':2,'transacciones_ventas':50000,'importaciones_costos':2000,'logistica_inventario':54000,'despachos_pedidos':20000,'marketing_campanas':1500,'encuestas_mercado':5000,'monitoreo_ti':180,'rrhh_personal':180}
keys={'catalogo_marcas':['IdMarca'],'catalogo_productos':['IdProducto'],'locales_hiraoka':['IdTienda'],'dim_canales':['IdCanal'],'transacciones_ventas':['IdVenta'],'importaciones_costos':['IdImportacion'],'logistica_inventario':['IdProducto','IdTienda','FechaSnapshot'],'despachos_pedidos':['IdDespacho'],'marketing_campanas':['IdCampania','Fecha'],'encuestas_mercado':['IdRespuesta'],'monitoreo_ti':['IdSistema','Fecha'],'rrhh_personal':['IdArea','Fecha']}
checks=[]; all_data={}
for name,num in expected.items():
    d=pd.read_csv(out/(name+'.csv')); all_data[name]=d; assert len(d)==num and not d.duplicated(keys[name]).any() and not d.isna().any().any(),name
    for key,valids in [('IdProducto',pids),('IdMarca',mar.IdMarca),('IdTienda',stores),('IdCanal',can.IdCanal)]:
        if key in d: assert d[key].isin(valids).all(),(name,key)
    checks.append(f'{name}.csv: {len(d):,} filas; claves/granularidad únicas; sin nulos; FK de catálogo válidas')
assert len(used)==sum(x[13] for x in camp) # ComprasGeneradas, índice 13
assert (stock==init+receipts.sum(axis=0)-sold.sum(axis=0)).all()
(out.parent/'Validacion.txt').write_text('\n'.join(checks)+'\n\nTotal archivos: 12\nTotal filas: 133208\nHechos: 132860\nInventario: balance de unidades inicial + recepciones - ventas comprobado; sin stock negativo.\nMarketing: compras atribuidas sin duplicar líneas de venta.\nNo se ha ejecutado el PBIX ni validado DAX en Power BI.\n',encoding='utf-8')
print('\n'.join(checks))
