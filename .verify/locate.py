import pathlib, re

BARE = re.compile(r'\[([A-Z][A-Z0-9-]{1,30})\]')

DEFAULTS = {
 'corpus/01-scopes-boundaries-consolidation.md': {
   'GHGP-CORP':'ch. 3-4','GHGP-S3':'ch. 1','GHGP-S2':'§7.4','ITU-SUP57':'§6',
   'CKH-GHG':'p. 2','ITU-SUP64':'§10','NGMN-ESR':'§2.3','SBTI-CNZS':'C16, p. 21'},
 'corpus/03-data-quality-uncertainty.md': {
   'GHGP-S3':'§7.3','GHGP-S3-GUIDE':'"Data quality"'},
 'corpus/04-emission-factors.md': {'IEA':'Emissions Factors 2025'},
 'corpus/07-cat3-fuel-energy-related.md': {
   'GHGP-S3':'§5.5, Category 3','ITU-SUP57':'Category 3','GHGP-S2':'ch. 6',
   'DESNZ-2026':'"WTT- fuels"','IEA':'Emissions Factors 2025'},
 'corpus/08-other-upstream.md': {
   'GHGP-S3':'§5.5, Categories 4-8','ITU-SUP64':'§10','NGMN-ESR':'§2.3'},
 'corpus/09-downstream-non-use.md': {
   'GHGP-S3':'§5.5, Categories 9-14','ITU-SUP57':'Category 12, p. 64','NGMN-ESR':'§2.3'},
 'corpus/11-cat15-investments.md': {
   'GHGP-S3':'§5.5, Category 15','GSMA-MNZ-2026':'p. 33',
   'PCAF':'Part A, "Attribution of emissions", p. 41'},
 'corpus/17-transition-plan-frameworks.md': {
   'TPT':'pp. 15-16, 21','IFRS-S2':'para. 14(a)(iv), p. 11'},
 'corpus/18-transition-plan-components.md': {'GSMA-MNZ-2026':'ch. 4','ITU-SUP57':'§6'},
 'corpus/19-measurement-workflow.md': {'GHGP-S3':'ch. 11'},
 'corpus/20-calculation-recipes.md': {
   'GHGP-S2':'§7.4','GHGP-S3':'§5.5, Category 2','ITU-SUP57':'Category 8',
   'PCAF':'Part A, "Attribution of emissions", p. 41'},
 'corpus/21-enablement-avoided-emissions.md': {
   'ITU-L1480':'§3.2','GHGP-PRODUCT':'§11.2-11.3.2','GHGP-FAQ':'Q12, pp. 19-20',
   'BIESER-2024':'"Results and discussion"'},
 'corpus/reference/glossary.md': {
   'GHGP-S3':'§5.5','GHGP-CORP':'ch. 3-4','GHGP-S2':'§7.4','PCAF':'Part A, ch. 5',
   'GHGP-PRODUCT':'§11.2-11.3.2','ITU-L1480':'§3.2',
   'GHGP-S3-GUIDE':'"Selecting calculation methods"','SBTI-CNZS':'C16, p. 21',
   'ERICSSON-RAN':'"Where the energy goes"','TPT':'pp. 15-16, 21'},
}

# (filename, unique line substring, key, locator)
OVERRIDES = [
 ('corpus/01-scopes-boundaries-consolidation.md','The scopes are defined','GHGP-CORP','ch. 1-2'),
 ('corpus/01-scopes-boundaries-consolidation.md','The scopes are defined','GHGP-S3','ch. 1'),
 ('corpus/01-scopes-boundaries-consolidation.md','requires the consolidation approach','GHGP-S3','ch. 11'),
 ('corpus/01-scopes-boundaries-consolidation.md','leased towers as Category 8','ITU-SUP57','Category 8'),
 ('corpus/01-scopes-boundaries-consolidation.md','Manufacturing emissions of a leased tower','ITU-SUP57','Category 8'),
 ('corpus/01-scopes-boundaries-consolidation.md','Avoiding "disappearing" emissions','ITU-SUP57','Category 8'),
 ('corpus/07-cat3-fuel-energy-related.md','quality criteria for instruments','GHGP-S2','§7.5'),
 ('corpus/17-transition-plan-frameworks.md','`[TPT]`','TPT','p. 21'),
 ('corpus/17-transition-plan-frameworks.md','In June 2025 the IFRS Foundation','IFRS-S2','June 2025 guidance, p. 11'),
 ('corpus/reference/glossary.md','**Data quality indicator','GHGP-S3','§7.3'),
 ('corpus/reference/glossary.md','**Primary data','GHGP-S3','§7.3'),
 ('corpus/reference/glossary.md','**Secondary data','GHGP-S3','§7.3'),
 ('corpus/reference/glossary.md','**Contractual instrument','GHGP-S2','§7.5'),
 ('corpus/reference/glossary.md','**Scope 2','GHGP-S2','ch. 4'),
 ('corpus/reference/glossary.md','**Transmission and distribution','GHGP-S2','ch. 6'),
 ('corpus/reference/glossary.md','**Greenhouse gas','GHGP-CORP','ch. 1'),
 ('corpus/reference/glossary.md','**Scope 1','GHGP-CORP','ch. 4'),
 ('corpus/reference/glossary.md','**Product carbon footprint','GHGP-PRODUCT','ch. 2'),
 ('corpus/reference/glossary.md','**Spend-based method','GHGP-S3-GUIDE','"Spend-based method"'),
 ('corpus/reference/glossary.md','**Supplier-specific method','GHGP-S3-GUIDE','"Supplier-specific method"'),
]

changed_total = 0
for path in sorted(pathlib.Path('corpus').rglob('*.md')):
    rel = str(path)
    text = path.read_text(encoding='utf-8')
    lines = text.splitlines(keepends=True)
    defaults = DEFAULTS.get(rel, {})
    out = []
    counter = [0]
    for line in lines:
        def repl(m):
            key = m.group(1)
            loc = None
            for f, sub, k, l in OVERRIDES:
                if f == rel and sub in line and k == key:
                    loc = l
                    break
            if loc is None:
                loc = defaults.get(key)
            if loc is None:
                return m.group(0)
            counter[0] += 1
            return f'[{key}, {loc}]'
        out.append(BARE.sub(repl, line))
    if counter[0]:
        path.write_text(''.join(out), encoding='utf-8')
        changed_total += counter[0]
        print(f'{rel}: {counter[0]} located')
print('TOTAL located:', changed_total)

remaining = 0
for path in sorted(pathlib.Path('corpus').rglob('*.md')):
    n = len(BARE.findall(path.read_text(encoding='utf-8')))
    if n:
        remaining += n
        print('STILL BARE', path, n)
print('TOTAL still bare:', remaining)
