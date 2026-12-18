# Synthetic engineering notes

The team calls this smart approval. On approval, the server records a digest of
the payee, amount, and currency. At execution it computes the digest again and
rejects a changed transaction. A one-use marker is mentioned in the design, but
these notes do not say how concurrent requests are handled. Expiration and the
serialization format are not documented. Sales says it is 40 percent faster;
no measurement or comparison workload is supplied.

Ada recalls suggesting a content-bound approval. Ben implemented the code.
No dated design note or full proposed claim set is supplied. Their exact
contributions to any claimed combination remain to be established.

Do not infer that the implementation uses a five-minute expiry, an atomic
transaction, or a particular hash algorithm. Those are open engineering questions.
