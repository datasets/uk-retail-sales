British shoppers spent 29% more in November 2026 than in an average month of 2019, petrol included, for about the same amount of goods. This dataset has monthly retail sales in Great Britain since 1988 by kind of shop, counted two ways, by how much people buy and by how much they spend, plus the share sold online. These Office for National Statistics (ONS) figures are the ones usually reported as "UK retail sales".

## What stands out

- **The amount bought has been below its 2019 average for 55 months in a row**, from May 2022 to November 2026. It was about 4% below in 2023 and 2024 and is now only just below, because people buy 15% less petrol and diesel. Without fuel, the amount bought was also below 2019 for most of that time, but is now 1.5% above, for 30% more money.
- **Food shops sell 6% less than in 2019 while taking 31% more.** The amount of food shoppers buy there is back to where it was in 2015.
- **April 2020 was the sharpest monthly fall since the series with fuel began in 1996.** Sales dropped 18% in a month. Non-food shops sold less than half of what they had in February, while food shops sold 5% more. By July total sales were above February's.
- **Online's share nearly doubled in a year.** It went from 20% of spending in February 2020 to a peak of 37% in February 2021, fell to 26% in mid-2022 and has climbed back to 30%, the highest since April 2021. For food shops it is 11%.

## Data

- `data/retail-sales.csv`: amount bought (`volume_index`) and amount spent (`value_index`) for all retailing with and without fuel and eight kinds of shop. Series start in 1988, or 1996 for fuel and the total that includes it.
- `data/online-sales.csv`: the share of sales made online, with and without seasonal adjustment, and online spending per week in millions of pounds, from November 2006 for the total and 2008 for each kind of shop.

Both indexes are set so that 2024 averages 100, when sales came to £515 billion. The amount bought is spending with price changes taken out, so the gap between the two is inflation.

## Caveats

- The figures cover England, Scotland and Wales, not Northern Ireland.
- They count goods, not services: no restaurants, hotels, holidays or tickets. They are totals, not per person.
- Seasonal adjustment is redone every month, so past figures shift slightly. In September 2025 ONS corrected an error in its adjustment that had affected January to May 2025; this data includes the correction.
- Online shares leave out fuel.

## Source and licence

Office for National Statistics, [Retail Sales Index](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/datasets/retailsales), November 2026 release, retrieved 23 December 2026. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Comparisons with 2019 are our own calculation from the published index.

## Upkeep

Updated monthly. ONS usually publishes on a Friday about three weeks after the month ends; the next release is on 22 January 2027. An automatic job checks every Friday and replaces the whole history, revisions included. Figures quoted above are from the 18 December 2026 release.
