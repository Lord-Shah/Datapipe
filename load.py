import os
import openpyxl as op
import sources
def open_workbook(path):
    if os.path.exists(path):
        wb=op.load_workbook(path)
        return wb
    else:
        wb=op.Workbook()
        sheet=wb.active
        sheet.title="Sales"
        sheet.append(sources.SALES_COLUMNS)
        wb.create_sheet("Rejected")
        sheet=wb["Rejected"]
        sheet.append(sources.REJECTED_COLUMNS)
        wb.create_sheet("Summary")
        sheet=wb["Summary"]
        wb.create_sheet("Run_History")
        sheet=wb["Run_History"]
        sheet.append(sources.HISTORY_COLUMNS)
        return wb
def existing_order_ids(sheet):
    s=set()
    for row in sheet.iter_rows(min_row=2, values_only=True):
        s.add(row[0])
    return s
def rejected_key(values):
    rr=[]
    for i in values:
        if i==None:
            rr.append("")
        else:
            rr.append(str(i))
    return tuple(rr)
def existing_rejected_keys(sheet):
    ss=set()
    for row in sheet.iter_rows(min_row=2, values_only=True):
        aa=rejected_key(row)
        ss.add(aa)
    return ss
def add_sales_rows(sheet, rows):
    ya=existing_order_ids(sheet)
    skipped=0
    loaded=0
    counter=0
    for i in rows:   
        if i["order_id"] in ya:
            skipped=skipped+1
        else:
                sheet.append([rows[counter][j] for j in sources.SALES_COLUMNS])
                ya.add(i["order_id"])
                loaded=loaded+1
        counter=counter+1
    return loaded, skipped
def add_rejected_rows(sheet, rows):
    yy=existing_rejected_keys(sheet)
    counter=0
    for i in rows:
        ee=[rows[counter].get(j) for j in sources.REJECTED_COLUMNS]
        tester=rejected_key(ee)
        if tester not in yy:
                    sheet.append(ee)
                    yy.add(i["order_id"])
        counter=counter+1
    return
def load(path, good_rows, bad_rows):
    ff=open_workbook(path)
    dd, tt= add_sales_rows(ff["Sales"],good_rows)
    add_rejected_rows(ff["Rejected"],bad_rows)
    return (ff,dd,tt)
def save_workbook(workbook, path):
    ww=path+".tmp"
    workbook.save(ww)
    os.replace(ww, path)