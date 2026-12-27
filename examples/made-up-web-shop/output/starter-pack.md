# Starter pack: online shop, checkout

> Example output. The shop, documents, tickets and answers are made up.

## The product
An online shop. Customers fill a cart, use vouchers and pay, with or without an account. You test the checkout by hand.

## What to test first

Whether staging can charge real money or email real customers is not known. So no test here places an order. Stop at the payment page.

1. **Paying.** Harm: customers cannot buy (checkout-requirements.md) or pay a wrong amount (guess). Likely: DEMO-431 (cart and payment page show different totals) and DEMO-425 (invoice orders stay pending) are open. DEMO-412 (order created twice) and DEMO-391 (cart lost after a refused payment) were fixed in the last two months.
   *Try:* put two products in the cart, note the total and continue to the payment page. *Expected:* the same total (C1).
2. **Vouchers and delivery cost.** Harm: customers pay too much, or the shop earns too little (guess). Likely: four of the ten resolved bugs are about vouchers, more than any other component (DEMO-405, DEMO-398, DEMO-377, DEMO-321), and DEMO-428 waits for a retest.
   *Try:* fill the cart to exactly 50.00 EUR, then add a voucher for 5.00 EUR. *Expected:* free delivery before the voucher, and a delivery cost after it (C2). If delivery stays free, either staging uses the 40.00 EUR limit from qa-welcome.md, or DEMO-398 is back.
3. **Guest checkout.** Harm: new customers cannot buy (guess). Likely: DEMO-351, the guest order email had no order number.
   *Try:* start without an account. *Expected:* you reach the payment page and are not asked to register (C6).

## How we work
- Report bugs in the Jira project DEMO. Statuses seen: Open, In Progress, Ready for QA. "Ready for QA" probably means waiting for a retest (guess).
- **Bug report** (qa-welcome.md): build number, browser, steps, expected result, actual result.
- Test cases, and who triages and closes: not found.

**From ticket to users**
- **How often:** every second Thursday (qa-welcome.md, March 2026).
- **What QA checks:** regression tests on staging the day before (qa-welcome.md).
- **Stages, what must pass, who approves, and how a bad release or urgent fix is handled:** not found.

## Where and how to test
- **Staging:** https://staging.shop.test. The build number is in the page footer (qa-welcome.md).
- **Login:** you cannot log in yet. The QA lead gives access.
- **Browsers:** the latest Chrome, Safari and Firefox, on computers and phones (qa-welcome.md).
- **Not found:** whether staging reaches real payments or customers, how it differs from production, test vouchers, commands to run the app, and where production problems show up.

## Questions for the team
Ask the first two today. They block most checkout tests.
- **QA lead:** can I get a staging account and test vouchers?
- **QA lead:** can an order on staging charge real money or send emails to real people?
- **Product owner:** is delivery free from 50.00 EUR (C2) or 40.00 EUR (qa-welcome.md)?
- **Product owner:** are the harms marked "guess" right?
- **Developers:** which build has the fix for DEMO-428, and does a removed voucher count as used (C3)?
- **QA lead:** which outside rules affect our testing, and which test data may we use?
- **QA lead:** where are manual and automated tests, who triages and closes bugs, and how does staging differ from production?
- **Development lead:** may I read the code, and which commands run the app?
- **Development lead:** which stages and checks must a release pass, who approves it, and how are bad releases, urgent fixes and production problems handled?

## First week
- **Day 1:** ask the questions above. Open staging and find the build number.
- **Day 2:** once you can log in, run tests 1 and 3. Until then, read the requirements and prepare the retest.
- **Day 3:** retest DEMO-428, "Voucher cannot be removed from the cart". The ticket has no acceptance criteria, so these checks use rules from the requirements:
  1. Remove the voucher. The total from before the voucher comes back (C4).
  2. With 50.00 EUR in the cart and a 5.00 EUR voucher, remove the voucher. Delivery is free again (C2, C4).
  3. Repeat check 1 as a guest (C4, C6).
- **Day 4:** explore vouchers for one hour, starting with test 2. Write down what you tried and what surprised you.
- **Day 5:** share your notes, and go through the open questions with the QA lead.

## What this is based on
26 December 2026: two documents, 10 resolved and 5 open bugs from Jira exports. There is no commit, because there is no code access. Step 4 is waiting, step 5 used the tickets alone, and Confluence was not read.
