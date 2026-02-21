import time

from playwright.sync_api import Playwright, expect


def test_e2e(playwright:Playwright):
   browser= playwright.chromium.launch(headless=False)
   context=browser.new_context()
   page = context.new_page()
   page.goto("https://rahulshettyacademy.com/client/")

   page.get_by_placeholder("email@example.com").fill("pranithi@gmail.com")
   page.get_by_placeholder("enter your passsword").fill("Pranithi@2023")
   page.locator("#login").click()

   zara=page.locator(".col-lg-4").filter(has_text="ZARA COAT 3")
   zara.get_by_role("button",name="Add To Cart").click()

   page.locator("button[routerlink ='/dashboard/cart']").click()
   page.get_by_role("button",name="Checkout").click()
   page.get_by_placeholder("Select Country").type("ind", delay=200)
   page.get_by_text("India", exact=True).click()
   page.locator(".action__submit").click()
   #Thankyou for the order.
   expect(page.get_by_text(" Thankyou for the order.")).to_have_text("Thankyou for the order.")
   time.sleep(2)


