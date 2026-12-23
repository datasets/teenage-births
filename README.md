Around the world there were 38 births for every 1,000 women aged 15 to 19 in 2024, down from 66 in 2000. In South Korea there was less than one. In the Central African Republic there were 161. This dataset gives the rate for 217 countries and territories, and for the world and eight regions, every year since 1960.

Updated annually, when the World Bank takes in new United Nations estimates. The latest figures are for 2024.

## What stands out

- **The rate has fallen almost everywhere.** It is lower than in 2000 in 209 of the 217 places. Vietnam and Uzbekistan are among the eight where it is higher.
- **Africa south of the Sahara is far above the rest.** The rate there is 92 per 1,000, against 50 in Latin America and the Caribbean and 6.5 in the European Union. Of the 18 places above 100, all are in Africa.
- **The United States has come down fast.** It went from 88 in 1960 to 48 in 2000 and 12 in 2024. That is still about twice the EU's rate.
- **Chile has fallen faster than almost anywhere.** It went from 53 in 2010 to under 6 in 2024.
- **The EU isn't all the same.** Bulgaria has 38 and Romania 33. Denmark has about one.

## Data

### data/teenage-births.csv

One row per country or territory and year, with the number of births per 1,000 women aged 15 to 19.

### data/regions.csv

The same for the world, seven World Bank regions and the European Union.

## Caveats

- **These are estimates.** The UN works them out from birth registers where those are complete, and from censuses and surveys elsewhere. Where nothing on mothers' ages exists, it uses a model. The newest years are the least certain, and past years change with each new edition.
- **Sources disagree on India.** The UN has its rate at 14 in 2020. India's [National Family Health Survey](https://dhsprogram.com/methodology/survey/survey-display-541.cfm) of 2019–21 found 43. India is so big that this also affects the figures for South Asia and the world.
- **It counts births, not pregnancies.** Those that end in abortion or miscarriage are not in it. Births to girls under 15 are not in it either.
- **It is a rate, not a share of young women who are mothers.** One woman can have more than one birth before she is 20.
- **Regions are the World Bank's.** Its Middle East and North Africa group now includes Afghanistan and Pakistan.

For how many children women have over a lifetime, see [Completed Cohort Fertility](https://datahub.io/core/completed-cohort-fertility).

## Source and licence

Source: World Bank, World Development Indicators, [adolescent fertility rate](https://data.worldbank.org/indicator/SP.ADO.TFRT) (SP.ADO.TFRT), updated 16 December 2026 and retrieved 23 December 2026. The World Bank takes it from the UN Population Division's [World Population Prospects](https://population.un.org/wpp/).

Licence: [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by), as the World Bank states for this indicator. Credit the World Bank and the UN Population Division. We rounded the figures to one decimal place and shortened some country names. Neither body has checked this version.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/teenage-births/blob/main/.github/workflows/update.yml) downloads the figures on the 9th of January, April, July and October. The build stops if a country has a gap, a region is missing or a rate is out of range. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only, no key).
