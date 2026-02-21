import playwright
import pytest
from playwright.sync_api import Playwright
from pytest_bdd import given, when, then, parsers, scenarios
from pytest_bdd.types import WHEN

from EndtoEnd_Ecomm.conftest import setbrowser
from EndtoEnd_Ecomm.pageObject.LoginPage import LoginPage
from EndtoEnd_Ecomm.pageObject.Orders import Orders
from EndtoEnd_Ecomm.utils.Api_BasewithJson import API

scenarios('feature/ordervalidation.feature')

@pytest.fixture
def shared_data():
    return {}

@pytest.fixture(scope="session")
def usercredentials():
    return {}

@given('API request for token generation')
def generateToken(playwright:Playwright):
    baseuri = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
    pass


@when(parsers.parse('client sends a valid post http method with valid {email} and {password}'))
def tokenRequest(playwright:Playwright,email,password,shared_data,usercredentials):
    baseuri = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
    response = baseuri.post("/api/ecom/auth/login",
                            data={"userEmail": email, "userPassword": password},
                            )
    shared_data['resp'] = response
    usercredentials["email"] = email
    usercredentials["password"] = password


@then('verify status as ok')
def verifyStatus(playwright:Playwright,shared_data):
    response = shared_data['resp']
    assert response.ok

@then('valid token should be generated')
def validatetoken(playwright:Playwright, shared_data):
    response = shared_data['resp']
    responseBody = response.json()
    print(responseBody["token"])
    return responseBody["token"]


@given('API request for placing an order with valid token')
def placeOrder(playwright:Playwright, shared_data,usercredentials):
    A_utils = API()
    orderid = A_utils.getOrder(playwright, usercredentials)
    shared_data['orderid'] = orderid

@when('Client logins to the homepage')
def homepage(usercredentials,setbrowser):
    email = usercredentials["email"]
    password = usercredentials["password"]
    lp = LoginPage(setbrowser)
    lp.navigateToUrl()
    lp.logintoUrl(email, password)

@when('clicks the orders page')
def orderPage(shared_data,setbrowser):
    orderid = shared_data['orderid']
    od = Orders(setbrowser)
    od.vieworder(orderid)
    shared_data['od'] = od

@then('order details should be visible')
def validateOrderDetails(shared_data):
    od=shared_data['od']
    od.validatemsg()








