"""Condition coverage and reference regressions; no executed agent trials."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from jsonschema import ValidationError
import self_description as check

ROOT = Path(__file__).resolve().parents[2]

class OperatingConditionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name) / 'description'
        shutil.copytree(ROOT / 'examples/personal-description/0.4.0', self.folder)

    def edit(self, file, fn):
        path = self.folder / file
        value = check.load(path); fn(value)
        path.write_text(json.dumps(value))
        index = check.load(self.folder / 'index.json')
        for item in index['artifacts']:
            if item['path'] == file: item['sha256'] = check.digest(path)
        (self.folder / 'index.json').write_text(json.dumps(index))

    def rejected(self, file, fn, message):
        self.edit(file, fn)
        with self.assertRaisesRegex((ValueError, ValidationError), message):
            check.validate(self.folder / 'index.json', ROOT)

    def test_three_contexts_keep_gaps_and_no_behavior_claim(self):
        for path, partial in [('personal-description/0.4.0', 1), ('family-description/0.1.0', 2), ('company-description/0.1.0', 2)]:
            with self.subTest(context=path):
                result = check.validate(ROOT / 'examples' / path / 'index.json', ROOT)
                self.assertEqual(sum(result['operatingConditionCounts'].values()), 6)
                self.assertEqual(result['operatingConditionCounts']['partial'], partial)
                self.assertFalse(result['behaviorTested'])
                a = check.load(ROOT / 'examples' / path / 'assessment.json')
                self.assertTrue(all(r['agreementStatus']=='not_confirmed' and r['behaviorEvidence']=='not_evaluated' for r in a['operatingConditions']))

    def test_omitted_condition_is_not_a_gap(self):
        self.rejected('assessment.json', lambda a: a['operatingConditions'].pop(), 'Incomplete operating-condition coverage')

    def test_duplicate_condition_rejected(self):
        self.rejected('assessment.json', lambda a: a['operatingConditions'].append(a['operatingConditions'][0]), 'Duplicate assessment')

    def test_unknown_method_rejected(self):
        self.rejected('assessment.json', lambda a: a['operatingConditions'][0].update(methodRefs=['invented']), 'Unresolved response method')

    def test_filled_response_requires_selected_method(self):
        self.rejected('assessment.json', lambda a: a['operatingConditions'][0].update(methodRefs=['schedule-meeting']), 'unselected method')

    def test_filled_response_cannot_omit_method(self):
        self.rejected('assessment.json', lambda a: a['operatingConditions'][0].update(methodRefs=[]), 'requires a selected method')

    def test_gap_requires_route(self):
        self.rejected('assessment.json', lambda a: a['operatingConditions'][2].update(followUpRefs=[]), 'Gap requires')

    def test_authored_instruction_cannot_be_behavior_evidence(self):
        self.rejected('assessment.json', lambda a: a['operatingConditions'][0].update(behaviorEvidence='tested_with_evidence',behaviorEvidenceRefs=['R-RESPONSE-METHOD']), 'Unresolved behavior evidence')

    def test_unresolved_claim_rejected(self):
        self.rejected('assessment.json', lambda a: a['operatingConditions'][0].update(profileRefs=['invented']), 'Unresolved assessment claim')

    def test_missing_mechanism_can_remain_a_routed_gap(self):
        self.edit('assessment.json', lambda a: a['operatingConditions'][0].update(fillStatus='missing',profileRefs=[],methodRefs=[],followUpRefs=['FUP-RESPONSE-REVIEW']))
        result = check.validate(self.folder / 'index.json', ROOT)
        self.assertEqual(result['operatingConditionCounts']['missing'], 1)

if __name__ == '__main__': unittest.main()
