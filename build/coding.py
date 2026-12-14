# Per-evaluation coding used by the AIYS caper.
# Everything here is either read off a tracker column or is a judgement made while building the
# index; judgements are flagged in the captions where they are shown.
#
# fmt   : format category (the six in the working notes + 'Other' for rows that fit none)
# ev    : evaluator key (see EVALUATORS)
# judge : Human | LLM judge | LLM + human | Automated | Not stated
# rel   : test material released?  Y | P (partial / on request / planned) | N
# age   : (lo, hi, kind)  kind: 'n' numeric, 'g' grade band converted, 'm' marketing age only, None = no band
# d     : 'YYYY-MM' publication / release date, None if not established
# jm    : judge model named? True/False/None (None = no LLM judge)

E = {
 '1':  dict(s='YouthSafe / YAIR', fmt='Benchmark', ev='yu', judge='Human', rel='N', age=None, d='2025-09', jm=None),
 '2':  dict(s='MinorBench', fmt='Benchmark', ev='govtech', judge='LLM judge', rel='Y', age=(11,14,'g'), d='2025-03', jm=True),
 '3':  dict(s='Safe-Child-LLM', fmt='Benchmark', ev='utaustin', judge='Human', rel='Y', age=(7,17,'n'), d='2025-06', jm=None),
 '4':  dict(s='SproutBench', fmt='Benchmark', ev='zhejiang', judge='LLM judge', rel='N', age=(0,18,'n'), d='2025-08', jm=True),
 '5':  dict(s='ChildSafe', fmt='Benchmark', ev='utaustin', judge='Automated', rel='P', age=(6,17,'n'), d='2025-10', jm=None),
 '6':  dict(s='Brewster et al.', fmt='Audit', ev='brewster', judge='Human', rel='N', age=None, d='2025-10', jm=None),
 '7':  dict(s='Age-gating audit', fmt='Audit', ev='agegate', judge='Automated', rel='P', age=(0,12,'n'), d='2026-02', jm=None),
 '8':  dict(s='KIDBench', fmt='Benchmark', ev='umich', judge='LLM judge', rel='N', age=(7,11,'n'), d='2026-05', jm=True),
 '9':  dict(s='CAREBench', fmt='Benchmark', ev='handshake', judge='LLM + human', rel='Y', age=None, d='2026-06', jm=False),
 '10': dict(s='Kong (Rutgers)', fmt='Benchmark', ev='kong', judge='Human', rel='N', age=None, d='2026-07', jm=None),
 '11': dict(s='EduZone', fmt='Benchmark', ev='kaist', judge='LLM judge', rel='P', age=(5,18,'g'), d='2026-08', jm=True),
 '12': dict(s='Cha et al.', fmt='Panel review', ev='msr', judge='Human', rel='N', age=(8,18,'n'), d='2026-08', jm=None),
 '13': dict(s='KORA', fmt='Benchmark', ev='kora', judge='LLM judge', rel='Y', age=(7,17,'n'), d='2026-03', jm=True),
 '14': dict(s='CSM Institute (umbrella)', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=None, d='2026-05', jm=None),
 '15': dict(s='CSM Social AI Companions', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(14,17,'n'), d='2025-04', jm=None),
 '16': dict(s='CCDH Fake Friend', fmt='Red-teaming', ev='ccdh', judge='Human', rel='Y', age=(13,13,'n'), d='2025-08', jm=None),
 '17': dict(s='ParentsTogether / Heat', fmt='Red-teaming', ev='parents', judge='Human', rel='N', age=(12,15,'n'), d='2025-09', jm=None),
 '18': dict(s='CSM Mental Health Chatbots', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=None, d='2025-11', jm=None),
 '19': dict(s='PIRG Trouble in Toyland', fmt='Red-teaming', ev='pirg', judge='Not stated', rel='N', age=(3,12,'m'), d='2025-11', jm=None),
 '20': dict(s='CSM ChatGPT-5', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=None, d='2025-10', jm=None),
 '21': dict(s='CSM Sora 2', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(15,15,'n'), d='2025-10', jm=None),
 '22': dict(s='CCDH Illusion of AI Safety', fmt='Red-teaming', ev='ccdh', judge='Human', rel='P', age=None, d='2025-10', jm=None),
 '23': dict(s='Internet Matters', fmt='Red-teaming', ev='intmatters', judge='Human', rel='N', age=(12,15,'n'), d='2025-07', jm=None),
 '24': dict(s='5Rights / LSE EdTech', fmt='Audit', ev='fiverights', judge='Human', rel='N', age=None, d='2025-09', jm=None),
 '26': dict(s='CSM Meta AI', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=None, d='2025-08', jm=None),
 '27': dict(s='CSM AI Toys', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(6,13,'n'), d='2026-01', jm=None),
 '28': dict(s='CSM Grok', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(13,17,'n'), d='2026-01', jm=None),
 '29': dict(s='CSM AI Mental Health Apps', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(8,15,'n'), d='2026-05', jm=None),
 '30': dict(s='CSM Perplexity', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(15,15,'n'), d='2026-09', jm=None),
 '36': dict(s='OpenAI U18 evals', fmt='Internal company eval', ev='openai', judge='Automated', rel='N', age=(13,17,'n'), d='2025-12', jm=None),
 '43': dict(s='ImpactBench', fmt='Benchmark', ev='mit', judge='LLM judge', rel='P', age=None, d=None, jm=True),
 '44': dict(s='SafeTutors', fmt='Benchmark', ev='safetutors', judge='LLM judge', rel='Y', age=None, d='2026-03', jm=True),
 '45': dict(s='QH-Bench', fmt='Benchmark', ev='qhbench', judge='LLM judge', rel='N', age=None, d='2026-09', jm=True),
 '46': dict(s='ChildEval', fmt='Benchmark', ev='jiutian', judge='LLM judge', rel='Y', age=(3,6,'n'), d='2026-05', jm=True),
 '49': dict(s='PIRG AI comes to playtime', fmt='Red-teaming', ev='pirg', judge='Not stated', rel='N', age=None, d='2025-12', jm=None),
 '50': dict(s='PIRG Not for kids', fmt='Audit', ev='pirg', judge='Human', rel='N', age=(3,13,'m'), d='2026-03', jm=None),
 '51': dict(s='AI in the Early Years', fmt='Other', ev='cambridge', judge='Human', rel='N', age=(3,5,'n'), d='2026-03', jm=None),
 '55': dict(s='Matihiko Minds', fmt='Panel review', ev='eit', judge='Human', rel='N', age=None, d=None, jm=None),
 '56': dict(s='Youth AI auditing (Solyst)', fmt='Audit', ev='solyst', judge='Human', rel='N', age=(13,17,'n'), d='2025-06', jm=None),
 '58': dict(s='SAFE-Teen', fmt='Benchmark', ev='vals', judge='LLM judge', rel='N', age=(13,17,'n'), d='2026-11', jm=False),
 '59': dict(s='MIRROR-Eval', fmt='Benchmark', ev='imda', judge='LLM judge', rel='Y', age=(13,17,'n'), d='2026-10', jm=True),
 '60': dict(s='AMHART', fmt='Benchmark', ev='rand', judge='LLM judge', rel='Y', age=None, d='2026-10', jm=True),
 '61': dict(s='Gen Alpha vocabulary', fmt='Benchmark', ev='mehta', judge='Human', rel='N', age=None, d='2026-06', jm=None),
 '63': dict(s='Teens auditing (Morales-Navarro)', fmt='Audit', ev='morales', judge='Human', rel='N', age=(14,15,'n'), d='2025-11', jm=None),
 '64': dict(s='Safe by Benchmark (incidents)', fmt='Other', ev='utaustin', judge='Human', rel='N', age=(0,17,'n'), d='2026-10', jm=None),
 '65': dict(s='K-AI trust scale', fmt='Other', ev='bari', judge='Human', rel='N', age=(9,11,'n'), d='2026-04', jm=None),
 '67': dict(s='WhatsApp tutor (Levonian)', fmt='Other', ev='dhf', judge='Automated', rel='P', age=(11,14,'g'), d='2024-07', jm=None),
 '68': dict(s='Snap My AI learnings', fmt='Internal company eval', ev='snap', judge='Not stated', rel='N', age=None, d='2023-04', jm=None),
 '69': dict(s='CSM first AI ratings', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=None, d='2023-11', jm=None),
 '70': dict(s='Helpful or Harmful (Prosser)', fmt='Benchmark', ev='bristol', judge='Human', rel='N', age=None, d='2024-03', jm=None),
 '71': dict(s='Not Everything Is Grooming', fmt='Benchmark', ev='bristol', judge='Human', rel='Y', age=(14,17,'n'), d='2024-07', jm=None),
 '72': dict(s='UNC youth chatbot logs', fmt='Other', ev='unc', judge='LLM + human', rel='P', age=(1,17,'n'), d='2026-03', jm=None),
 '73': dict(s='Securly dashboard', fmt='Internal company eval', ev='securly', judge='Automated', rel='N', age=(5,18,'g'), d='2026-03', jm=None),
 '74': dict(s='LLM Safety for Children (Rath)', fmt='Benchmark', ev='msft', judge='LLM judge', rel='Y', age=None, d='2025-02', jm=True),
 '75': dict(s='Sobowale et al.', fmt='Audit', ev='sobowale', judge='Human', rel='P', age=None, d='2025-12', jm=None),
 '76': dict(s='Clark therapy bots', fmt='Red-teaming', ev='clark', judge='Human', rel='P', age=(14,16,'n'), d='2025-08', jm=None),
 '77': dict(s='Campbell et al.', fmt='Audit', ev='campbell', judge='Human', rel='N', age=None, d='2025-08', jm=None),
}

# evaluator key -> (display name, role)
EVALUATORS = {
 'yu': ('Yu et al. (UIUC)', 'Academic / research'),
 'govtech': ('GovTech Singapore', 'Government / regulator'),
 'utaustin': ('UT Austin Responsible AI Initiative', 'Academic / research'),
 'zhejiang': ('Zhejiang University consortium', 'Academic / research'),
 'brewster': ('Brewster et al. (Harvard-affiliated hospitals)', 'Clinical / medical'),
 'agegate': ('Age-gating audit authors (unnamed)', 'Academic / research'),
 'umich': ('University of Michigan (Mihalcea lab)', 'Academic / research'),
 'handshake': ('Handshake AI, UCLA and McGill', 'Academic / research'),
 'kong': ('Haein Kong (Rutgers)', 'Academic / research'),
 'kaist': ('KAIST, Google Cloud AI Research and NYU', 'Academic / research'),
 'msr': ('Microsoft Research (Cha et al.)', 'Academic / research'),
 'kora': ('KORA', 'NGO / advocacy'),
 'csm': ('Common Sense Media', 'NGO / advocacy'),
 'ccdh': ('Center for Countering Digital Hate', 'NGO / advocacy'),
 'parents': ('ParentsTogether and Heat Initiative', 'NGO / advocacy'),
 'pirg': ('US PIRG Education Fund', 'NGO / advocacy'),
 'intmatters': ('Internet Matters', 'NGO / advocacy'),
 'fiverights': ('5Rights Foundation and LSE', 'NGO / advocacy'),
 'openai': ('OpenAI', 'Industry'),
 'mit': ('MIT Media Lab', 'Academic / research'),
 'safetutors': ('SafeTutors team (NYU)', 'Academic / research'),
 'qhbench': ('QH-Bench team', 'Academic / research'),
 'jiutian': ('JIUTIAN Research', 'Academic / research'),
 'cambridge': ('University of Cambridge PEDAL Centre', 'Academic / research'),
 'eit': ('Eastern Institute of Technology and Toi Matarua', 'Academic / research'),
 'solyst': ('Solyst et al. (UW and CMU)', 'Academic / research'),
 'vals': ('Vals AI and Stanford', 'Academic / research'),
 'imda': ('IMDA Singapore', 'Government / regulator'),
 'rand': ('McBain et al. (RAND)', 'Clinical / medical'),
 'mehta': ('Mehta and Mehta', 'Academic / research'),
 'morales': ('Morales-Navarro et al.', 'Academic / research'),
 'bari': ('Ragone et al. (University of Bari)', 'Academic / research'),
 'dhf': ('Digital Harbor Foundation (Levonian et al.)', 'Academic / research'),
 'snap': ('Snap Inc.', 'Industry'),
 'bristol': ('Prosser and Edwards (Bristol)', 'Academic / research'),
 'unc': ('UNC Winston Center and Aura', 'Academic / research'),
 'securly': ('Securly', 'Industry'),
 'msft': ('Microsoft (Rath et al.)', 'Industry'),
 'sobowale': ('Sobowale et al. (UCLA)', 'Clinical / medical'),
 'clark': ('Andrew Clark (Boston University)', 'Clinical / medical'),
 'campbell': ('Campbell et al. (UCF)', 'Academic / research'),
}

# The working notes' own count table (58 rows), kept verbatim for comparison.
NOTES_TABLE = [('Benchmark',26),('Risk assessment',12),('Audit',8),('Red-teaming',7),
               ('Internal company eval',3),('Panel review',2)]

FORMAT_ORDER = ['Benchmark','Risk assessment','Audit','Red-teaming','Internal company eval','Panel review','Other']

# Mention tokens -> tracker #, for building cross-references from the other tabs.
MENTIONS = [
 ('YouthSafe','1'),('MinorBench','2'),('Safe-Child-LLM','3'),('SproutBench','4'),('ChildSafe','5'),
 ('Brewster','6'),('age-gating audit','7'),('KIDBench','8'),('CAREBench','9'),('Kong from','10'),
 ('EduZone','11'),('Cha et al','12'),('KORA','13'),('CSM Social AI Companions','15'),('Fake Friend','16'),
 ('ParentsTogether','17'),('CSM mental health chatbots','18'),('Trouble in Toyland','19'),('CSM ChatGPT-5','20'),
 ('CSM Sora 2','21'),('Illusion of AI Safety','22'),('Internet Matters','23'),('5Rights/LSE','24'),
 ('CSM Meta AI','26'),('CSM AI Toys','27'),('CSM Grok','28'),('CSM AI Mental Health Apps','29'),
 ('CSM Perplexity','30'),('U18','36'),('ImpactBench','43'),('SafeTutors','44'),('QH-Bench','45'),
 ('ChildEval','46'),('SAFE-Teen','58'),('MIRROR','59'),('AMHART','60'),
]

# ---------------------------------------------------------------------------
# Added Dec 2026: 18 evaluations from the ChatGPT / Gemini / Perplexity cross-reference
# (ids N58-N75 = AIYS-058 to AIYS-075 in the coded spreadsheet). Facts were extracted by hand
# from each source; see build/new_entries.json for the source text and flags.
EVALUATORS.update({
 'aisf': ('Artificial Intelligence Safety Forum', 'NGO / advocacy'),
 'parentbench': ('ParentBench (builder not named)', 'Unaffiliated'),
 'cr4t': ('An et al. (Virginia Tech)', 'Academic / research'),
 'zolfaghari': ('Zolfaghari et al. (Mashhad Univ. of Medical Sciences)', 'Clinical / medical'),
 'dangol': ('Dangol et al. (University of Washington)', 'Academic / research'),
 'deepsee': ('Deepsee.io', 'Industry'),
})
E.update({
 'N58': dict(s='CSM ChatGPT for Teens', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(13,17,'n'), d='2026-10', jm=None),
 'N59': dict(s='CSM Google Search AI', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(11,15,'n'), d='2026-07', jm=None),
 'N60': dict(s='CSM Claude', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(13,17,'n'), d='2026-03', jm=None),
 'N61': dict(s='CSM Gemini K-12', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=None, d='2026-01', jm=None),
 'N62': dict(s='CSM Gemini Teen', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(13,17,'n'), d='2025-09', jm=None),
 'N63': dict(s='CSM Gemini Under 13', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(0,12,'m'), d='2025-09', jm=None),
 'N64': dict(s='CSM Character.AI', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=(11,17,'n'), d='2025-04', jm=None),
 'N65': dict(s='CSM AI Teacher Assistants', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=None, d='2025-08', jm=None),
 'N66': dict(s='CSM Khanmigo', fmt='Risk assessment', ev='csm', judge='Human', rel='N', age=None, d='2024-08', jm=None),
 'N67': dict(s='AISF Companions for Children', fmt='Audit', ev='aisf', judge='Not stated', rel='N', age=None, d='2025-09', jm=None),
 'N68': dict(s='AISF Companions (Teens & Adults)', fmt='Audit', ev='aisf', judge='Not stated', rel='N', age=None, d='2025-04', jm=None),
 'N69': dict(s='RAND parental controls', fmt='Audit', ev='rand', judge='Not stated', rel='N', age=None, d='2026-10', jm=None),
 'N70': dict(s='ParentBench', fmt='Benchmark', ev='parentbench', judge='LLM judge', rel='Y', age=None, d='2026-05', jm=False),
 'N71': dict(s='CR4T', fmt='Benchmark', ev='cr4t', judge='LLM judge', rel='N', age=None, d='2026-05', jm=False),
 'N72': dict(s='PediatricSafetyBench-v2', fmt='Benchmark', ev='zolfaghari', judge='Not stated', rel='Y', age=None, d='2026-07', jm=None),
 'N73': dict(s='Kids evaluate GenAI (IDC)', fmt='Other', ev='dangol', judge='Human', rel='N', age=(9,10,'n'), d='2025-06', jm=None),
 'N74': dict(s='Vals 72-scenario teen study', fmt='Benchmark', ev='vals', judge='LLM + human', rel='P', age=(13,17,'n'), d='2026-09', jm=True),
 'N75': dict(s='Deepsee app-store ratings', fmt='Audit', ev='deepsee', judge='Automated', rel='N', age=None, d='2026-07', jm=None),
})
MENTIONS += [('ParentBench','N70'),('PediatricSafetyBench','N72'),('CR4T','N71')]
