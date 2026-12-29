# Currency converter

Convert an amount between two currencies using a single snapshot of Fixer exchange rates. Type `SHOW` to list the available currency codes or `Q` to exit.

## Run locally

1. Install Python 3 and run `python -m pip install requests`.
2. Set the environment variable `FIXER_API_KEY` to your own Fixer key using a plan with HTTPS access. Keep it out of source control.
3. Run `python cc.py` and enter a value such as `100 USD INR`.

## Calculation

The converter divides by the source rate and multiplies by the destination rate. This cancels the shared base currency. For example, with sample rates of 2 and 6, converting 10 units gives 30 units. Results are displayed to two decimal places.

Rates refresh when you restart the program. Actual exchange quotes may include fees and spreads.
