#!/usr/bin/env python3
import xml.etree.ElementTree as ET, csv, sys, glob, os
rootdir = sys.argv[1] if len(sys.argv)>1 else '.'
files = glob.glob(os.path.join(rootdir, '*.xml'))
files.extend(glob.glob(os.path.join(rootdir, '**', '*.xml'), recursive=True))
files = sorted(list(set(files))) # remove duplicates and sort
fields = ['report_org','report_contact','policy_domain','header_from','envelope_from','envelope_to','source_ip','count','disposition','dkim_eval','spf_eval','dkim_pass','spf_pass','dkim_selector','dkim_domain','spf_domain','date_begin','date_end','file']
with open('dmarc.csv','w',newline='') as f:
    w=csv.DictWriter(f,fields); w.writeheader()
    for fp in files:
        r=ET.parse(fp).getroot(); R=lambda p:(r.findtext(p) or '')
        b,e=R('report_metadata/date_range/begin'),R('report_metadata/date_range/end')
        for rec in r.findall('.//record'):
            T=lambda p:(rec.findtext(p) or '')
            dks=rec.findall('auth_results/dkim'); spf=rec.find('auth_results/spf')
            w.writerow(dict(
                report_org=R('report_metadata/org_name'), report_contact=R('report_metadata/email'),
                policy_domain=R('policy_published/domain'), date_begin=b, date_end=e, file=os.path.relpath(fp,rootdir),
                header_from=T('identifiers/header_from'), envelope_from=T('identifiers/envelope_from'), envelope_to=T('identifiers/envelope_to'),
                source_ip=T('row/source_ip'), count=T('row/count'), disposition=T('row/policy_evaluated/disposition'),
                dkim_eval=T('row/policy_evaluated/dkim'), spf_eval=T('row/policy_evaluated/spf'),
                dkim_pass=any((x.findtext('result') or '').lower()=='pass' for x in dks),
                spf_pass=(spf is not None and (spf.findtext('result') or '').lower()=='pass'),
                dkim_selector=(dks and dks[0].findtext('selector') or ''), dkim_domain=(dks and dks[0].findtext('domain') or ''),
                spf_domain=(spf is not None and spf.findtext('domain') or '')
            ))
