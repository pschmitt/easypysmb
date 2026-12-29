import unittest
from unittest import mock

from easypysmb import EasyPySMB


class BackupFileTest(unittest.TestCase):
    def test_copies_binary_file(self):
        data = bytes(range(256))
        stored = {}

        def retrieve(share, path, file_obj):
            file_obj.write(data)

        def store(share, path, file_obj):
            stored[share, path] = file_obj.read()

        with mock.patch("easypysmb.easypysmb.SMBConnection") as conn:
            conn.return_value.retrieveFile.side_effect = retrieve
            conn.return_value.storeFile.side_effect = store
            smb = EasyPySMB("server", netbios_name="SERVER")
            smb.backup_file(
                "b.bin", "a.bin", share_name="src", backup_share_name="dst"
            )

        self.assertEqual(stored, {("dst", "b.bin"): data})


if __name__ == "__main__":
    unittest.main()
