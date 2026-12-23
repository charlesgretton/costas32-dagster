# SAT campaign ledgers (Paper 8)

Two derived ledgers of the transpose-symmetric SAT campaign:

- `f2_campaign_all.csv`: all 256 regions with two fixed points. Every row has status `UNSAT-UNCERTIFIED`;
  243 were closed by Dagster's native split and 13 by Kissat within four hours.
- `sample_inventory.csv`: a stratified sample of 225 regions (1 with no fixed point, 24 with two, 100 with
  four, 100 with six), with CNF digests, Stage-1 status and the accepted closure.

**Not here:** the final inventory covering all 44,947 regions, and the raw solver and master logs. Paper 8's
statement that every region received an UNSAT verdict rests on those; until they are deposited, the
repository records that result for the f = 2 regions and the sample only. The independent direct search
(`../../campaign32/`) determines the same result without them.

`UNSAT-UNCERTIFIED` means the solver reported unsatisfiable and no proof was logged.
