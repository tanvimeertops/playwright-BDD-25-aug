import re
from behave import given,when,then 

@given('I navigate to the dynamic table page')
def steps_navigate_dynamic_page(context):
    context.page.goto("https://practice.expandtesting.com/dynamic-table",
                    wait_until='domcontentloaded')

@when('I fetch CPU value for Chrome from the table')
def steps_fetch_from_table(context):
    header=context.page.locator('//*[@id="core"]/div/div/div[2]/div/div[2]/table/thead/tr').all_inner_texts()[0].split()
    print(f"header {header}")
    cpu_col_num=header.index("CPU")
    print(f"cpu index :{cpu_col_num}")
    rows=context.page.locator('//*[@id="core"]/div/div/div[2]/div/div[2]/table/tbody/tr')
                            
    row_count=rows.count()
    print(f'row count : {row_count}')
    cols=context.page.locator('//*[@id="core"]/div/div/div[2]/div/div[2]/table/tbody/tr[1]/td')
    col_count=cols.count()
    print(f'col count {col_count}')
    for i in range(row_count):
        row_cell=[c.strip() for c in rows.nth(i).locator('td').all_inner_texts()]
        print(f'row cell :{row_cell}')
        if "Chrome" in row_cell:
            data = row_cell[cpu_col_num]
            print(f'chrome CPU :{data}')
            context.cpu_value=data
            break
            
@when('I fetch CPU value from the label')
def steps_fetch_value(context):
    label_text = context.page.locator("#chrome-cpu").text_content() 
    print(f"Label text: {label_text}")  
    match = re.search(r"\d+(?:\.\d+)?%", label_text)
    assert match
    context.label_value = match.group(0)
    print(f"Extracted label value: {context.label_value}")


@then('both values should match')
def steps_both_val_match(context):
    assert context.cpu_value == context.label_value