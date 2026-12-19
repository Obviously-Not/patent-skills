# Synthetic engineering notes

The team calls this smart approval. On approval, the server records a digest of
the payee, amount, and currency. At execution it computes the digest again and
rejects a changed transaction. A one-use marker is mentioned in the design.
Sales says it is 40 percent faster.

Ada recalls suggesting a content-bound approval. Ben implemented the code.
