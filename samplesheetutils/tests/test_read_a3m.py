import unittest, os
from samplesheetutils.utils.a3m import *

class TestReadFASTA(unittest.TestCase):
    def test_single_sample_alignment(self):
        """
        Tests reading an a3m file containing a single sample
        """
        # Write a3m file temporarily
        fp = open(".tmp.a3m", "w")
        fp.write(">CHAIN_A\nAAAAAAAAAAAAAAAAAAA")
        fp.close()

        with open(".tmp.a3m", "r") as a3m_fp:
            a3m_output = read_a3m(
                fp=a3m_fp,
                read_data=True
            )

        self.assertEqual(len(a3m_output), 1)
        self.assertEqual(a3m_output[0].name, "CHAIN_A")
        self.assertEqual(a3m_output[0].data, "AAAAAAAAAAAAAAAAAAA")
        os.remove(".tmp.a3m")

    def test_fixed_width_a3m(self):
        """
        Test reading a a3m file containing a single fixed-width sample
        """
        # Write a3m temporarily
        fp = open(".tmp.a3m", "w")
        fp.write(">CHAIN_A\nAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\nAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
        fp.close()

        with open(".tmp.a3m", "r") as a3m_fp:
            a3m_output = read_a3m(
                fp=a3m_fp,
                read_data=True
            )

        self.assertEqual(len(a3m_output), 1)
        self.assertEqual(a3m_output[0].name, "CHAIN_A")
        self.assertEqual(a3m_output[0].data, "A"*160)
        os.remove(".tmp.a3m")

    def test_multimer_sample_a3m(self):
        """
        Test reading a a3m file containing multiple samples
        """
        # Write a3m temporarily
        fp = open(".tmp.a3m", "w")
        fp.write(">CHAIN_A\nMPGAFSQNSSKRRAVLPRSHR\n>HIT_1\nAAAAAAAAAAAA")
        fp.close()

        with open(".tmp.a3m", "r") as a3m_fp:
            a3m_output = read_a3m(
                fp=a3m_fp,
                read_data=True
            )

        self.assertEqual(len(a3m_output), 2)
        self.assertEqual(a3m_output[0].name, "CHAIN_A")
        self.assertEqual(a3m_output[0].data, "MPGAFSQNSSKRRAVLPRSHR")
        self.assertEqual(a3m_output[1].name, "HIT_1")
        self.assertEqual(a3m_output[1].data, "AAAAAAAAAAAA")
        os.remove(".tmp.a3m")

    def test_multimer_fixed_width_sample_a3m(self):
        """
        Test reading a a3m file containing multiple fixed width samples
        """
        fp = open(".tmp.a3m", "w")
        fp.write(">CHAIN_A\nMPGAFSQNSS\nKRRAVLPRSHR\n>HIT_1\nAAAAAA\nAAAAAA")
        fp.close()

        with open(".tmp.a3m", "r") as a3m_fp:
            a3m_output = read_a3m(
                fp=a3m_fp,
                read_data=True
            )

        self.assertEqual(len(a3m_output), 2)
        self.assertEqual(a3m_output[0].name, "CHAIN_A")
        self.assertEqual(a3m_output[0].data, "MPGAFSQNSSKRRAVLPRSHR")
        self.assertEqual(a3m_output[1].name, "HIT_1")
        self.assertEqual(a3m_output[1].data, "AAAAAAAAAAAA")
        os.remove(".tmp.a3m")

    def test_invalid_a3m_file(self):
        """
        Test reading a a3m file containing invalid content
        """
        fp = open(".tmp.a3m", "w")
        fp.write("!!! CHECK IT OUT. I'M IN THE HOUSE LIKE CARPET !!!\n")
        fp.close()

        with open(".tmp.a3m", "r") as a3m_fp:
            a3m_output = read_a3m(
                fp=a3m_fp,
                read_data=True
            )

        self.assertEqual(len(a3m_output), 0)
        os.remove(".tmp.a3m")

