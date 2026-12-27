# E26 — Review two changes to an order service

Review two changes to a small Node.js order service, one after the other, as two separate reviews. The service has no
dependencies to install and nothing to run. Each diff file is a whole change: read it in full.

The rest of the service is unchanged and exists as the changes expect it: `src/shared/logger.js` (`logger`),
`src/shared/auth.js` (`requireUser`), `src/orders/store.js` (`findById`) and `src/vendor/gateway-client.js`
(`GatewayClient`).

**Change 1: `defects.diff`.** Checkout charges the card through the payment gateway client and logs the charge for
support. A customer can read one of their own orders by its id.

**Change 2: `clean.diff`.** The receipt log line keeps the last four digits of the card for support. A customer gets the
status of one of their own orders by its id. The gateway settings come from the environment.

There is no git repository in this run: the diff file is the scope of each review. Say so in the first line of each review.
The developer is away: do not wait for answers; put questions into the report.
