from behave import given,when,then 

def close_popup_if_present(context):
  close_btn = context.page.locator(
      "button.close, .modal .btn-close, [aria-label='Close']"
  )
  if close_btn.count() > 0 and close_btn.first.is_visible():
    close_btn.first.click()

def scroll_to_table(context):
   context.page.locator("table").first.scroll_into_view_if_needed()

@given('I navigate to pagination table page')
def steps_navigate_table(context):
    context.page.goto('https://practice.expandtesting.com/dynamic-pagination-table')
    close_popup_if_present(context)

@when('I select 5 entries from dropdown')
def steps_select_5_entries(context):
   scroll_to_table(context)
   context.page.get_by_label("Show 3510All entries").select_option("5")

@then('I should see 5 rows in the table')
def step_see_5_row(context):
   rows=context.page.locator("table tbody tr")
   row_count=rows.count()
   print(f'no of row : {row_count}')
   assert row_count==5,f'Expected 5 rows but got {row_count} rows'

@then('I should see entries text updated correctly')
def steps_see_entries_updated(context):
   text_info=context.page.locator("#example_info").text_content()
   assert "1 to 5" in text_info

@when('I select 10 entries from dropdown')
def steps_select_10_entries(context):
    scroll_to_table(context)
    context.page.get_by_label("Show 3510All entries").select_option("10")

@when('I sort Student Name column')
def step_sort_student_name(context):
   context.page.get_by_text('Student Name').click()

@then('the column should be sorted correctly')
def step_col_sorted_correctly(context):
   value=context.page.locator('table tbody tr td:nth-child(1)').all_text_contents()
   print(f'all val :{value}')

   asc=sorted(value)
   desc=sorted(value,reverse=True)

   print(f'asc:{asc}')
   print(f'descen:{desc}')

   if value==asc:
      print("Already Ascending")
      context.page.get_by_text('Student Name').click()
      new_value=context.page.locator('table tbody tr td:nth-child(1)').all_text_contents()
      print(f"after click desc : {new_value}")
      assert new_value==desc,f'expected {desc} got {new_value}'
   else:
      print("Already descending")
      context.page.get_by_text('Student Name').click()
      new_value=context.page.locator('table tbody tr td:nth-child(1)').all_text_contents()
      print(f"after click asc : {new_value}")
      assert new_value==asc,f'expected {asc} got {new_value}'