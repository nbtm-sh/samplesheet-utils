import unittest, yaml, os
from samplesheetutils.utils.output import *
from samplesheetutils.utils.sample import *

class TestCreateYAML(unittest.TestCase):
    def test_create_yaml_single_sample(self):
        sample_input = Sample("TEST", ".tmp.yaml", "AAAAAA")

        with open(".tmp.yaml", "w") as fp:
            create_yaml_rfaa(sample_input, fp)

        fp = open(".tmp.yaml", "r")
        fp_data = fp.read()
        fp.close()

        self.assertEqual(fp_data, 'sequences:\n- protein:\n    id: TEST\n    sequence: AAAAAA\nversion: 1\n')
        os.remove(".tmp.yaml")

    def test_create_yaml_multiple_sample(self):
        sample_input = []
        sample_input.append(Sample("TEST1", ".tmp1.yaml", "AAAAAA"))
        sample_input.append(Sample("TEST2", ".tmp2.yaml", "AAAAAA"))
        sample_input.append(Sample("TEST3", ".tmp3.yaml", "AAAAAA"))

        for i in range(len(sample_input)):
            with open(f".tmp.{str(i)}.yaml", "w") as fp:
                create_yaml_rfaa(sample_input[i], fp)

        for i in range(len(sample_input)):
            fp = open(f".tmp.{str(i)}.yaml", "r")
            fp_data = fp.read()
            fp.close()

            self.assertEqual(fp_data, 'sequences:\n- protein:\n    id: TEST\n    sequence: AAAAAA\nversion: 1\n')
        for i in range(len(sample_input)):
            os.remove(f".tmp.{str(i)}.yaml")

    def test_create_samplesheet_csv_single_sample(self):
        sample_input = Sample("TEST", ".tmp.yaml", "AAAAAA")

        with open(".tmp.yaml", "w") as fp:
            create_yaml_rfaa(sample_input, fp)
        
        with open(".tmp.csv", "w") as fp:
            create_csv([sample_input], "id", "fasta", fp)

        fp = open(".tmp.csv")
        fp_data = fp.read()
        fp.close()

        self.assertEqual(fp_data, "id,fasta\nTEST,.tmp.yaml\n")
   
        os.remove(".tmp.yaml")
        os.remove(".tmp.csv") 
