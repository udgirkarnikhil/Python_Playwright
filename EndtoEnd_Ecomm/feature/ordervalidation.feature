Feature: Placing order and viewing the details

  Scenario Outline: Generating a valid token
    Given API request for token generation
    When client sends a valid post http method with valid <email> and <password>
    Then verify status as ok
    And valid token should be generated

  Examples:
    |email               | password      |
    |pranithi@gmail.com  | Pranithi@2023 |

  Scenario: placing an order and view details
    Given API request for placing an order with valid token
    When Client logins to the homepage
    And clicks the orders page
    Then order details should be visible