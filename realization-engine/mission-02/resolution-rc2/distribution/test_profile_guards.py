#!/usr/bin/env python3
"""Bounded preflight checks: reject unsafe destinations before reading/copying source."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import build_operational as builder

class OutputProtection(unittest.TestCase):
    def test_existing_work_survives(self):
        with tempfile.TemporaryDirectory(prefix='valiris-profile-guard-') as name:
            output=Path(name)/'output';output.mkdir();sentinel=output/'work.txt';sentinel.write_text('keep this work')
            with patch.object(builder,'select_sources',side_effect=AssertionError('selection must not start')):
                with self.assertRaises(FileExistsError):builder.build_operational(output)
            self.assertEqual(sentinel.read_text(),'keep this work')
    def test_existing_archive_survives(self):
        with tempfile.TemporaryDirectory(prefix='valiris-profile-guard-') as name:
            output=Path(name)/'output';archive=Path(name)/'kept.zip';archive.write_bytes(b'original archive')
            with patch.object(builder,'select_sources',side_effect=AssertionError('selection must not start')):
                with self.assertRaises(FileExistsError):builder.build_operational(output,archive)
            self.assertEqual(archive.read_bytes(),b'original archive');self.assertFalse(output.exists())
    def test_source_output_and_recursive_archive_are_refused(self):
        with patch.object(builder,'select_sources',side_effect=AssertionError('selection must not start')):
            with self.assertRaises(ValueError):builder.build_operational(builder.MISSION/'cases'/'unused-profile-test')
        with tempfile.TemporaryDirectory(prefix='valiris-profile-guard-') as name:
            output=Path(name)/'output'
            with patch.object(builder,'select_sources',side_effect=AssertionError('selection must not start')):
                with self.assertRaises(FileExistsError):builder.build_operational(output,output/'self.zip')
            self.assertFalse(output.exists())

if __name__=='__main__':unittest.main()
