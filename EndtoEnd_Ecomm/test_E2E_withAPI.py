import time
from playwright.sync_api import Playwright
from EndtoEnd_Ecomm.utils.Api_Base import API

def test_e2e(playwright:Playwright):
   browser= playwright.chromium.launch(headless=False)
   context=browser.new_context()
   page = context.new_page()
   page.goto("https://rahulshettyacademy.com/client/")

   #Place order with API
   A_utils=API()
   orderid=A_utils.getOrder(playwright)


   page.get_by_placeholder("email@example.com").fill("pranithi@gmail.com")
   page.locator("#userPassword").fill("Pranithi@2023")
   page.locator("#login").click()

   page.locator("button[routerlink ='/dashboard/myorders']").click()
   history=page.locator("tr").filter(has_text=orderid)
   history.get_by_role("button",name="View").click()
   tagline=page.locator(".tagline").text_content()
   assert(tagline,"Thank you for Shopping With Us")
   time.sleep(5)





