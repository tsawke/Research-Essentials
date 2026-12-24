Research Essentials
===================

These two introductory lessons pair English slides with separate Chinese speaking notes. Each lesson works offline after you clone the repository.

`Episode 0 <Anonymized/outputs/research-101-ep00/>`_ introduces the series in three slides. `Episode 1 <Anonymized/outputs/research-101-ep01/>`_ uses 17 slides to explain degrees, research roles and academic careers. Open either folder's ``index.html`` in a browser. Use the arrow keys to move through each example and press G for the contents.

Rebuild the anonymized edition
------------------------------

Run these commands from the repository root with Python 3. The first two scripts rebuild the slides and narration. The last checks that the slide data matches the published lessons and creates local preview archives.

.. code-block:: sh

   cd Anonymized
   python work/ep00/build.py
   python work/ep01/build.py
   python work/package_course.py

See the `teaching notes <Anonymized/docs/>`_ for lesson plans, sources and terminology. This edition uses system fonts and replaces the original biography with a guide for new readers.
