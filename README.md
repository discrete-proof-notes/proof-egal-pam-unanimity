# Egal-PAM violates pair unanimity even with two voters

[Original question / 原题](https://www.ifaamas.org/Proceedings/aamas2021/pdfs/p665.pdf#page=5)

Jain, Talmon and Bulteau conjecture immediately after Proposition 3.10 that Egal-PAM violates the pair-unanimity axiom of Definition 3.6. An elementary example confirms the conjecture for every tie-breaking convention. Use the authors' pair utility, scoring each unordered pair +1 for matching the voter's decision, 0 for separating a pair the voter joins, and −1 for joining a pair the voter separates. [AAMAS 2021 article, §3](https://www.ifaamas.org/Proceedings/aamas2021/pdfs/p665.pdf#page=5)

Partition six projects into triples A and B. The first voter puts all six together. The second voter returns the two triples. Both agree on every internal pair of each triple. A unanimous outcome must keep each triple intact, leaving two possibilities. Keeping the triples separate yields minimum voter utility 6 (six internal pairs). Putting all projects together yields minimum utility −3 (six internal agreements and nine cross disagreements for voter two).

Now move one project of A into B, obtaining blocks of sizes two and four. Voter one receives 7, the number of pairs inside the two blocks. Voter two agrees on ten pairs, loses one point on each of three newly joined cross pairs, and receives zero for the two formerly internal pairs separated. This voter also receives 7. The optimum is therefore at least 7, strictly above the maximum 6 of a unanimous outcome. Every optimum violates unanimity.

A second example forces all optimizers to violate the *same* pair. On five projects, use the ballot strings 00000, 00001, 00110, where equal digits identify membership in the same block. All ballots put projects 1 and 2 together. Among the 15 partitions that do so, the best minimum score is 3. Of all 52 partitions the only maximizers are 01001 and 01110, each with voter scores (4,5,4). Both separate 1 and 2. The attached short checker enumerates restricted growth strings and scores all ten pairs. The six-project argument above is independent of enumeration. AI-assisted proof for independent review.


## Reproduce

- `python batch4-egal-pam-check.py`
