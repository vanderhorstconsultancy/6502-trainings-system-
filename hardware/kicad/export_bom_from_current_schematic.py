#!/usr/bin/env python3
"""Build the purchasing BOM from the active KiCad schematic netlist, not the legacy generator."""
from pathlib import Path
import csv, subprocess, tempfile, xml.etree.ElementTree as ET
from collections import defaultdict
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT=Path(__file__).resolve().parents[1]
RELEASE=ROOT/'release'
PUR=RELEASE/'05_purchasing'
MAN=RELEASE/'01_manufacturing'
PUR.mkdir(parents=True,exist_ok=True)
MAN.mkdir(parents=True,exist_ok=True)

with tempfile.TemporaryDirectory(prefix='revp-bom-') as td:
    xml_path=Path(td)/'current.xml'
    subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','--output',str(xml_path),str(ROOT/'board.kicad_sch')],check=True)
    net=ET.parse(xml_path).getroot()

def fields(comp):
    return {f.attrib.get('name',''): (f.text or '').strip() for f in comp.findall('./fields/field')}

owned={'U1':'User-owned 6502 CPU','U2':'User-owned 32K SRAM','U3':'User-owned 32K EEPROM','U4':'User-owned 6522 VIA','U5':'User-owned ACIA','Y1':'User-owned 1.8432 MHz oscillator','Y2':'User-owned 1.000 MHz CPU oscillator; exact MPN not recorded'}
switch_refs={f'SW{i}' for i in range(1,21)}
components=[]
for comp in net.findall('./components/comp'):
    ref=comp.attrib['ref']; fs=fields(comp)
    val=(comp.findtext('value') or '').strip()
    footprint=(comp.findtext('footprint') or fs.get('Footprint','')).strip()
    mpn=fs.get('MPN','')
    manufacturer=fs.get('Manufacturer','')
    supplier=fs.get('Supplier','')
    supplier_pn=fs.get('Supplier Part Number','')
    url=fs.get('Supplier URL','')
    if ref=='R11' and not mpn:
        search='10k 1% 0.25W axial THT resistor, DIN0207, 10.16mm pitch'
    else:
        search=mpn or val
    status='CONFIRMED OWNED' if ref in owned else ('KEYPAD SWITCH — outside Mouser' if ref in switch_refs else 'PLAN TO BUY / VERIFY')
    components.append(dict(ref=ref,qty=1,value=val,footprint=footprint,mpn=mpn,search=search,manufacturer=manufacturer,supplier=supplier,supplier_pn=supplier_pn,url=url,status=status,notes=owned.get(ref,'')))

# Confirm schematic/PCB population parity before writing the BOM.
import pcbnew
board=pcbnew.LoadBoard(str(ROOT/'board.kicad_pcb'))
board_refs={fp.GetReference() for fp in board.GetFootprints() if not (fp.GetReference().startswith('H') and fp.GetReference()[1:].isdigit())}
sch_refs={c['ref'] for c in components}
if board_refs != sch_refs:
    raise SystemExit(f'BOM source mismatch: schematic-only={sorted(sch_refs-board_refs)}, PCB-only={sorted(board_refs-sch_refs)}')
components.sort(key=lambda x:(x['ref'][0],int(''.join(ch for ch in x['ref'] if ch.isdigit()) or 0),x['ref']))

# Per-reference current BOM, sourced from the active schematic and cross-checked to the PCB.
full_fields=['Reference','Quantity','Value / description','Footprint','Manufacturer Part Number','Manufacturer','Preferred supplier','Supplier part number','Supplier URL','Ownership / purchase status','Notes']
full_rows=[]
for c in components:
    full_rows.append({
        'Reference':c['ref'],'Quantity':1,'Value / description':c['value'],'Footprint':c['footprint'],
        'Manufacturer Part Number':c['mpn'],'Manufacturer':c['manufacturer'],'Preferred supplier':c['supplier'],
        'Supplier part number':c['supplier_pn'],'Supplier URL':c['url'],'Ownership / purchase status':c['status'],'Notes':c['notes']
    })
def write_csv(path,rows,fields):
    with path.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
write_csv(MAN/'BOM_from_current_PCB.csv',full_rows,full_fields)
write_csv(PUR/'Full_BOM_with_Sourcing.csv',full_rows,full_fields)

# Group Mouser search list by exact MPN + footprint + value; owned and MX switches excluded.
groups={}
for c in components:
    if c['ref'] in owned or c['ref'] in switch_refs: continue
    key=(c['search'],c['value'],c['footprint'],c['manufacturer'],c['supplier'],c['supplier_pn'],c['url'])
    g=groups.setdefault(key,{'qty':0,'refs':[]})
    g['qty']+=1; g['refs'].append(c['ref'])
mouser_rows=[]
for (search,val,fp,mfr,supp,supppn,url),g in groups.items():
    mouser_rows.append({
        'Manufacturer Part Number or Search Term':search,'Quantity':g['qty'],
        'Description':val,'Customer Reference':','.join(sorted(g['refs'])),
        'Verification status':'MPN from current schematic; verify Mouser stock, package, lead pitch and price before purchase'
    })
mouser_rows.sort(key=lambda r:r['Customer Reference'].split(',')[0])
mouser_fields=['Manufacturer Part Number or Search Term','Quantity','Description','Customer Reference','Verification status']
write_csv(PUR/'Mouser_Order_Search.csv',mouser_rows,mouser_fields)

# Preferred supplier list grouped by source part number.
supplier_groups={}
for c in components:
    if c['ref'] in owned or c['ref'] in switch_refs: continue
    supplier=c['supplier'] or 'Unassigned — search by MPN'
    part=c['supplier_pn'] or c['mpn'] or c['search']
    key=(supplier,part,c['mpn'],c['value'],c['footprint'],c['manufacturer'],c['url'])
    g=supplier_groups.setdefault(key,{'qty':0,'refs':[]})
    g['qty']+=1; g['refs'].append(c['ref'])
supplier_rows=[]
for (supplier,part,mpn,val,fp,mfr,url),g in supplier_groups.items():
    supplier_rows.append({'Preferred supplier':supplier,'Supplier part number / MPN':part,'Manufacturer Part Number':mpn,'Quantity':g['qty'],'Description':val,'References':','.join(sorted(g['refs'])),'Footprint':fp,'Manufacturer':mfr,'Supplier URL':url})
supplier_rows.sort(key=lambda r:(r['Preferred supplier'],r['References'].split(',')[0]))
supplier_fields=['Preferred supplier','Supplier part number / MPN','Manufacturer Part Number','Quantity','Description','References','Footprint','Manufacturer','Supplier URL']
write_csv(PUR/'Supplier_Order_List.csv',supplier_rows,supplier_fields)

# Inventory list includes the separately owned ZIF socket.
inventory=[]
for c in components:
    inventory.append({'Reference':c['ref'],'Board requirement':c['value'],'Quantity':1,'Status':c['status'],'Evidence / action':c['notes'] or ('Verify MPN, supplier stock and footprint before ordering' if c['status']=='PLAN TO BUY / VERIFY' else 'Source from keyboard specialist' if c['status'].startswith('KEYPAD') else '')})
inventory.append({'Reference':'U3 SOCKET','Board requirement':'28-pin DIP-28 ZIF socket','Quantity':1,'Status':'CONFIRMED OWNED','Evidence / action':'User previously confirmed the ZIF socket is already owned; verify lever orientation and footprint fit.'})
inventory_fields=['Reference','Board requirement','Quantity','Status','Evidence / action']
write_csv(PUR/'Inventory_Checklist.csv',inventory,inventory_fields)

# Preserve the existing specialist-only list (MX switches, keycaps, case hardware and heatsink).
oldpath=PUR/'6502_RevP_Order_and_Inventory.xlsx'
old_other=[]
if oldpath.exists():
    old=load_workbook(oldpath,data_only=True,read_only=True)
    if 'Other Suppliers' in old.sheetnames:
        old_other=list(old['Other Suppliers'].iter_rows(values_only=True))
if not old_other:
    old_other=[('Reference','Quantity','Board value / description','PCB footprint','Ownership evidence / action')]

# Rebuild a clean workbook with source-backed MPNs and clear order gates.
wb=Workbook()
ws=wb.active; ws.title='Current PCB BOM'
headers=['Reference','Qty','Value / description','Footprint','MPN','Manufacturer','Preferred supplier','Supplier part number','Supplier URL','Ownership status','Notes']
ws.append(headers)
for c in components:
    ws.append([c['ref'],1,c['value'],c['footprint'],c['mpn'],c['manufacturer'],c['supplier'],c['supplier_pn'],c['url'],c['status'],c['notes']])
mo=wb.create_sheet('Mouser Search')
mo.append(['MPN or search term','Qty','Description','References','Preferred supplier','Supplier part number','Supplier URL','Status'])
for (search,val,fp,mfr,supp,supppn,url),g in groups.items():
    mo.append([search,g['qty'],val,','.join(sorted(g['refs'])),supp,supppn,url,'Verify Mouser stock, price and exact package before purchase'])
other=wb.create_sheet('Other Suppliers')
for row in old_other: other.append(list(row))
inv=wb.create_sheet('Inventory Check')
inv.append(inventory_fields)
for r in inventory: inv.append([r[h] for h in inventory_fields])
read=wb.create_sheet('Read Me')
read.append(['6502 Hex Trainer Rev P — procurement workbook'])
read.append(['Source','Active board.kicad_sch netlist exported by KiCad 10 and cross-checked against root board.kicad_pcb.'])
read.append(['Design clock',"Y2 is the user's 1.000 MHz oscillator directly on CPU PHI0; no CPU divider. Y1 is the separate user-owned 1.8432 MHz oscillator; U11 divides it by four to 460.8 kHz for the ACIA."])
read.append(['Confirmed owned','U1 CPU, U2 SRAM, U3 EEPROM, U4 VIA, U5 ACIA, Y1 1.8432 MHz oscillator, Y2 1.000 MHz oscillator and U3 28-pin ZIF socket.'])
read.append(['Mouser search','Grouped by exact MPN and footprint where available; R11 has a generic search term because no MPN is assigned. This is not a live stock/price quote.'])
read.append(['Preferred suppliers','Supplier names and supplier part numbers are read from schematic fields. Where absent, search by MPN or choose a source; do not infer stock.'])
read.append(['JLCPCB assembly','The current exporter reports 47 of 112 parts without JLCPCB/LCSC part numbers. PCB fabrication is separate from turnkey assembly; expect to hand-supply or hand-solder those parts.'])
read.append(['Other suppliers','MX switches/keycaps, M3 inserts/screws/washers and the TO-220 heatsink are listed separately.'])
read.append(['Order gate','Prototype candidate only. Check the factory Gerber preview, MPN/package/lead pitch, power thermal margin and 5 V PDN before ordering.'])
read.append(['Counts',f'{len(components)} PCB parts; {len(mouser_rows)} grouped Mouser search lines; {len(supplier_rows)} preferred-source order lines; {sum(c["status"]=="CONFIRMED OWNED" for c in components)+1} owned items including the ZIF socket.'])
# Apply restrained spreadsheet formatting.
for sh in wb.worksheets:
    sh.freeze_panes='A2'
    sh.auto_filter.ref=sh.dimensions
    for cell in sh[1]:
        cell.font=Font(bold=True,color='FFFFFF')
        cell.fill=PatternFill('solid',fgColor='29445C')
        cell.alignment=Alignment(wrap_text=True,vertical='center')
    sh.row_dimensions[1].height=30
    for col in range(1,sh.max_column+1):
        vals=[len(str(sh.cell(row,col).value or '')) for row in range(1,min(sh.max_row,60)+1)]
        sh.column_dimensions[get_column_letter(col)].width=min(max(12,max(vals,default=10)+2),48)
    for row in sh.iter_rows(min_row=2):
        for cell in row: cell.alignment=Alignment(vertical='top',wrap_text=True)
wb.save(oldpath)
print(f'Wrote active PCB BOM: {len(components)} parts; Mouser search: {len(mouser_rows)} grouped lines; supplier list: {len(supplier_rows)} groups.')
print('Owned board parts:',[c['ref'] for c in components if c['ref'] in owned])
print('Parts with missing MPN:',[c['ref'] for c in components if not c['mpn'] and c['ref'] not in owned])