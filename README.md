# File Organizer

Organizes files by moving them from the selected directory into subfolders:

- By extension (extensionless files go into `no_extension`)
- By size (`small` < 1 MiB, `medium` from 1 MiB to < 100 MiB, `large` otherwise)
- By modification date (`YYYY-MM-DD`)

Only files directly inside the selected directory are processed; existing subfolders are left alone.

```python
from fileOrganizerService import FileService

service = FileService("/path/to/folder")
service.organizeByExtension()
```
