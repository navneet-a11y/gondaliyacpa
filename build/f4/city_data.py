# -*- coding: utf-8 -*-
"""Per-city data for the Family 4 city half: 12 services x 15 cities = 180 URLs.

Companion to jur_data.py, which covers the 13 jurisdictions. The two halves
answer plan line 1212 ("No service and place page publishes without its own
place data row and its own 120-word place paragraph") from DIFFERENT sources,
because no source gives both:

  jurisdictions   CRA T2 Corporate Statistical Tables, Table 1. A count of
                  corporations assessed for a tax year, by jurisdiction code.
  cities          Corporations Canada open data, the active CBCA bulk file,
                  counted by registered-office city. This is the source plan
                  line 1211 names for Family 3 and the one the city hubs
                  already publish, so a city hub and its twelve children now
                  quote one figure rather than two.

WHAT THE CITY FIGURE IS, AND WHAT IT IS NOT. It counts ACTIVE FEDERAL
corporations -- CBCA corporations -- whose registered office is in that city.
It is not a count of every corporation there: a corporation incorporated under
the Ontario Business Corporations Act is not in this file at all. Every page
label says "federal" for that reason. Overstating it as "corporations in
Toronto" would be a claim the file does not support.

THE PULL. build/f3/pull_corp_counts.py is the named repeatable source. Its
matching rule is province plus a case-insensitive city name, and the figures
below are ITS output, not a re-derivation: a second script written for this
module folded accents and collapsed whitespace as well, and returned 105,857
for Toronto against the puller's 105,854. Three rows is a trivial difference
and the larger figure is arguably the better one, but the city hubs publish the
puller's number and a hub that disagrees with its own children is a defect. The
puller is the source of record; this module quotes it.

AMALGAMATION. Where a city absorbed other municipalities, registered offices
filed under the old names are counted with it: an office in Scarborough is an
office in Toronto. The former-municipality figures are carried separately here
because for Toronto they are the page's subject, not a footnote.
"""
import jur_data as JD

CC_PULL = 'December 28, 2026'
CC_PULL_ISO = '2026-12-28'
CC_SOURCE = 'Corporations Canada open data, pulled ' + CC_PULL
CC_ROWS = 645918          # active CBCA rows in the file at that pull

CITIES = {

 'toronto': {
   'name': 'Toronto',
   'province': 'ontario',
   'province_name': 'Ontario',
   'hub': '/toronto/',
   'ptype': 'city',
   # Puller output, 2026-12-28. literal + former = total, asserted below.
   'literal': 80425,
   'former': [('Scarborough', 9210), ('North York', 9005),
              ('Etobicoke', 5642), ('East York', 865), ('York', 707)],
   'total': 105854,
   'amalgamated_on': 'January 1, 1998',
   # Same pull, same province, for the comparisons the copy makes. Quoted so
   # a claim about them can be re-checked at build time instead of recalled.
   'peers': {'Mississauga': 36498, 'Brampton': 67666, 'Ottawa': 34190,
             'Hamilton': 7342, 'Guelph': 2514, 'Windsor': 4694,
             'Oshawa': 4962},
 },

}


def _check(slug):
    c = CITIES[slug]
    tot = c['literal'] + sum(n for _, n in c['former'])
    assert tot == c['total'], (slug, tot, c['total'])
    assert c['province'] in JD._CRA['jurisdictions'], c['province']


for _s in CITIES:
    _check(_s)


def fee(slug):
    """A city takes the tax wording of the province it sits in."""
    return JD.fee(CITIES[slug]['province'])


def fee_title(slug):
    return JD.fee_title(CITIES[slug]['province'])


def overflow(slug):
    return JD.overflow(CITIES[slug]['province'])


def former_total(slug):
    return sum(n for _, n in CITIES[slug]['former'])


def former_share(slug):
    c = CITIES[slug]
    return 100.0 * former_total(slug) / c['total']


def n(v):
    return '{:,}'.format(v)


PLACE_PARA = {

 'toronto':
   'Toronto holds 105,854 active federal corporations, more registered '
   'offices than any other city in the country, and 25,429 of them are filed '
   'under a city that stopped existing on January 1, 1998. That is 24.0 per '
   'cent of the total, giving Scarborough, North York, Etobicoke, East York '
   'or York as the registered office of a corporation whose registered office '
   'is, in law, in Toronto. Scarborough alone accounts for 9,210 of them, '
   'more than Guelph and Windsor hold between them. A registered office is a '
   'record that stays exactly as it was entered until somebody files a change, '
   'and a corporation that has gone quiet is the last one to file anything. '
   'Neither the old name nor the new one alters the return the corporation '
   'owes.',

}


def place_rows(slug):
    """The place data row plan line 1212 makes mandatory, for a city.

    Differs from the jurisdiction row in what it can honestly carry: there is
    no CRA count for a city, so the local figure is the Corporations Canada
    one and the province's CRA count is shown beside it as context, each
    labelled with the source it came from.
    """
    c = CITIES[slug]
    prov = c['province']
    return [
      ('T2 filing deadline', 'Within six months of the fiscal year-end',
       'Income Tax Act'),
      ('Separate provincial corporate income tax return',
       'No. ' + c['province_name'] + ' corporate income tax is reported '
       'through the federal T2', JD.CRA_SOURCE),
      ('Active federal corporations with a registered office in ' + c['name'],
       n(c['total']), CC_SOURCE),
      ('Of those, recorded under a former municipality',
       n(former_total(slug)), CC_SOURCE),
      (c['province_name'] + ' corporations on the T2 rolls, 2023 tax year',
       JD.count(prov), JD.CRA_SOURCE),
      ('Filing route', 'T2 transmitted electronically to the Canada Revenue '
       'Agency by a registered EFILE electronic filer', 'Canada Revenue Agency'),
    ]


def unique_block(slug):
    """cnf_unique_data_block_json for a city. Unsourced fields are None."""
    c = CITIES[slug]
    prov = c['province']
    return {
      'place': c['name'],
      'place_type': 'city',
      'in_province': c['province_name'],
      'in_province_slug': prov,
      'registered_offices_federal_active': c['total'],
      'registered_offices_literal_city_name': c['literal'],
      'registered_offices_former_municipalities': {
        k: v for k, v in c['former']},
      'registered_offices_former_municipalities_total': former_total(slug),
      'registered_offices_former_municipalities_share_pct':
        round(former_share(slug), 1),
      'amalgamated_on': c['amalgamated_on'],
      'registered_offices_source': CC_SOURCE,
      'registered_offices_source_notes': [
        'Counts active federal corporations incorporated under the Canada '
        'Business Corporations Act only. A corporation incorporated '
        'provincially is not in this file.',
        'Counted by the registered-office city recorded on the corporation, '
        'which is not necessarily where it operates.',
        'Registered offices filed under a former municipality are counted '
        'with the city that absorbed it.',
        'The file held %s active rows at this pull.' % n(CC_ROWS)],
      'province_t2_rolls_2023': JD._CRA['jurisdictions'][prov]['count_2023'],
      'province_t2_rolls_source': JD.CRA_SOURCE,
      'provincial_corporate_return': JD.prov_return(prov),
      'corporate_income_tax_through_federal_t2': JD.prov_return(prov) is None,
      'filing_route': 'T2 transmitted electronically to the Canada Revenue '
                      'Agency by a registered EFILE electronic filer',
      'hst_charged': prov in JD.HST,
      'hst_rate': None,
      'registry_name': None,
      'annual_return_route': None,
      'annual_return_due': None,
      'annual_return_statute': None,
      'annual_return_fee': None,
      'unsourced_note':
        'Provincial registry facts were not sourceable when this page was '
        'built and are recorded as null rather than estimated, as on the '
        'jurisdiction pages.',
    }
