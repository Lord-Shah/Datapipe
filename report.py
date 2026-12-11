def calculate_summary(sales_sheet):
    store_totals={"Pune":0, "Mumbai":0, "Nagpur":0, "Nashik":0}
    for row in sales_sheet.iter_rows(min_row=2, values_only=True):
        if row[1]=="Pune":
            store_totals["Pune"]=store_totals["Pune"]+float(row[6])
        elif row[1]=="Mumbai":
            store_totals["Mumbai"]=store_totals["Mumbai"]+float(row[6])
        elif row[1]=="Nagpur":
            store_totals["Nagpur"]=store_totals["Nagpur"]+float(row[6])
        elif row[1]=="Nashik":
            store_totals["Nashik"]=store_totals["Nashik"]+float(row[6])
    product_totals={}
    for row in sales_sheet.iter_rows(min_row=2, values_only=True):
        if row[3] not in product_totals:
            product_totals.update({row[3]:row[6]})
        else:
            product_totals[row[3]]=product_totals[row[3]]+float(row[6])
    total_revenue=0
    for i in store_totals.values():
        total_revenue=total_revenue+i
    return (total_revenue, store_totals, product_totals)
def write_summary(workbook):
    # import openpyxl as op
    # wb=op.load_workbook(workbook)
    sheet=workbook["Summary"]
    sheet.delete_rows(1, sheet.max_row)
    c=calculate_summary(workbook["Sales"])
    sheet.append(["Total Revenue", c[0]])
    sheet.append(["Store", "Revenue"])
    sheet.append([])
    sorted_values=dict(sorted(c[1].items(), key=lambda item: item[1], reverse=True))
    # sorted_value=dict(sorted(c[2].items(), key=lambda item: item[1], reverse=True))
    for i in sorted_values.keys():
        sheet.append([i, sorted_values[i]])
    sheet.append([])
    # for i in sorted_value():
    #     sheet.append([i, sorted_value[i]])
    # wb.save(workbook)
    return
def get_status(failed_sources):
    if not failed_sources:
        return "Success"
    else:
        return "Partial"
def add_run_history(workbook, stats):
    from datetime import datetime
    import sources
    time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    failed_sources=""
    for i in stats["failed_sources"]:
        failed_sources=failed_sources+", "+i
    stats["failed_sources"]=failed_sources
    # import openpyxl as op
    # wb=op.load_workbook(workbook)
    sheet=workbook["Run_History"]
    stats.update({"run_time": time})
    sheet.append([stats.get(j) for j in sources.HISTORY_COLUMNS])
    return
def print_run_report(stats):
    print("="*50)
    print("DATAPIPE RUN REPORT")
    print(f"Status         :{stats["status"]}")
    print(f"Rows Read      :{stats["rows_read"]}")
    print(f"Loaded         :{stats["loaded"]}")
    print(f"Rejected       :{stats["rejected"]}")
    print(f"Skipped        :{stats["skipped"]}")
    if not stats["failed_sources"]:
        print(f"Failed Sources :None")
    else:
        print(f"Failed Sources :{stats["failed_sources"]}")
    print("="*50)