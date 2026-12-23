Around the world there were about 39 births for every 1,000 women aged 15 to 19 in 2023, down from 66 in 2000. In South Korea there was less than one. In the Central African Republic there were 163. This dataset gives the rate for 217 countries and territories, and for the world and eight regions, every year since 1960.

The figures are the United Nations' estimates up to 2023 and its projection for 2024. Updated annually by the World Bank; new estimates are due from the UN in 2027.

## What stands out

- **The rate has fallen almost everywhere.** In 2023 it was lower than in 2000 in 208 of the 217 places. Vietnam and Uzbekistan are among the eight where it was higher.
- **Africa south of the Sahara is far above the rest.** The rate there was 93 per 1,000 in 2023, against 51 in Latin America and the Caribbean and 7 in the European Union. Of the 18 places above 100, all are in Africa.
- **The United States has come down fast.** It went from 88 in 1960 to 48 in 2000 and 13 in 2023. That is still about twice the EU's rate.
- **The EU isn't all the same.** Bulgaria had 39 in 2023. Denmark had about one.

## Data

### data/teenage-births.csv

One row per country or territory and year, with the number of births per 1,000 women aged 15 to 19.

### data/regions.csv

The same for the world, seven World Bank regions and the European Union.

In both files `projection` is `yes` for years after 2023.

## Caveats

- **These are estimates.** The UN works them out from birth registers where those are complete, and from censuses and surveys elsewhere. Where nothing on mothers' ages exists, it uses a model. The newest years are the least certain, and past years change with each new edition. National offices can have other figures: for Chile the UN has 6.5 in 2023, while the country's own statistics office was [reported](https://www.cnnchile.com/pais/chile-tasa-fecundidad-16-mas-baja-historia_20250317/) to have 11 provisionally.
- **Sources disagree on India.** The UN has its rate at 14 in 2020. India's official Sample Registration System had [11 that year](https://mospi.gov.in/sites/default/files/reports_and_publication/statistical_publication/Women_Men/mw23/Health.pdf). But its [National Family Health Survey](https://dhsprogram.com/methodology/survey/survey-display-541.cfm) of 2019–21 found 43, for the three years before each interview. India is so big that this also affects the figures for South Asia and the world.
- **It counts births, not pregnancies.** Those that end in abortion or miscarriage are not in it. Births to girls under 15 are not in it either.
- **It is a rate, not a share of young women who are mothers.** One woman can have more than one birth before she is 20.
- **Regions are the World Bank's.** Its Middle East and North Africa group now includes Afghanistan and Pakistan. The World Bank has no figures for Taiwan.

For how many children women have over a lifetime, see [Completed Cohort Fertility](https://datahub.io/core/completed-cohort-fertility).

## Source and licence

Source: World Bank, World Development Indicators, [adolescent fertility rate](https://data.worldbank.org/indicator/SP.ADO.TFRT) (SP.ADO.TFRT), updated 16 December 2026 and retrieved 23 December 2026. The World Bank takes it from the UN Population Division's [World Population Prospects](https://population.un.org/wpp/).

Licence: [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by), as the World Bank states for this indicator. Credit the World Bank and the UN Population Division. We rounded the figures to one decimal place and shortened some country names. Neither body has checked this version.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/teenage-births/blob/main/.github/workflows/update.yml) downloads the figures on the 9th of January, April, July and October. When the World Bank loads a new UN edition, change `LAST_ESTIMATE` in `scripts/build.py`. The build stops if a country has a gap, a region is missing or a rate is out of range. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only, no key).
