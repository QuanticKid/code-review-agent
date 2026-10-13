\# Planted bugs



1\. db.py get\_user: SQL injection via f-string

2\. db.py count\_users: connection is never closed

3\. stats.py average: ZeroDivisionError on empty list

4\. stats.py add\_tag: mutable default argument shared between calls

5\. stats.py is\_adult: off-by-one, 18 should count as adult

6\. auth.py hash\_password: MD5 is unsuitable for passwords

7\. auth.py make\_reset\_token: random is not cryptographically secure, use secrets



Bonus: auth.py check\_password uses == instead of hmac.compare\_digest (timing attack)



Clean (should NOT be reported): db.py list\_emails, stats.py clamp

