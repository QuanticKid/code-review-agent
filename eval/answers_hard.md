\# Planted bugs (hard set)



1\. service.py order\_total: find\_product returns None for unknown names, so product\["price\_cents"] raises TypeError (cross-file). Same for reserve: KeyError on unknown name.

2\. repository.py reserve / service.py place\_order: negative quantity passes the stock check and increases stock (no validation).

3\. service.py place\_order: if a later item fails, earlier reservations are not rolled back (stock lost).

4\. pagination.py paginate: page is 1-based but start = page \* page\_size, so page 1 skips the first page.

5\. utils.py make\_multipliers: lambdas capture i by reference (late binding), all three multiply by 2.



Clean (should NOT be reported as bugs):

\- service.py apply\_discount (integer math is intentional and correct)

\- pagination.py total\_pages (correct ceiling division)

\- utils.py chunks



Neutral (fine either way): race condition in reserve if used from several threads.

