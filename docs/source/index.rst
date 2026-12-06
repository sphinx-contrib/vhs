Sphinx plugin for VHS
=====================

Sphinx-VHS is an integration plugin for Sphinx and VHS_,
a tool by charm_ that renders terminal commands into GIFs.
It allows referencing ``.tape`` files form your docs,
and rendering them during sphinx build.

.. _VHS: https://github.com/charmbracelet/vhs

.. _charm: https://charm.sh/


.. toctree::
    :hidden:
    :caption: Links

    GitHub <https://github.com/sphinx-contrib/vhs/>
    Issues <https://github.com/sphinx-contrib/vhs/issues>
    Changelog <https://github.com/sphinx-contrib/vhs/blob/main/CHANGELOG.md>


Quickstart
----------

1. Install the ``sphinx-vhs`` package:

   .. code-block:: console

       $ pip install sphinx-vhs

2. And add it to your ``conf.py``:

   .. code-block:: python

      extensions = ["sphinx_vhs", ...]

3. Now put some tapes into your documentation source dir,
   and use the **vhs** directive to render them:

   .. code-block:: rst

      .. vhs:: /_tapes/simple.tape
         :alt: A gif showing some hello-world text being typed into console.

   .. dropdown:: Example output

      .. highlights::

         .. vhs:: /_tapes/simple.tape
            :alt: A gif showing some hello-world text being typed into console.

Oh, and don't forget to compile with ``SPHINXOPTS="-j auto"`` to speed things up.
Sphinx-VHS can process tapes in parallel, but only if you let it.


Usage
-----

.. rst:directive:: .. vhs:: <path>

   The **vhs** directive has all the same attributes as the figure_,
   so you can caption it and reference it. Path is relative to the current doc file;
   if it starts with ``/``, it is relative to the content root, just like with
   the figure_ directive.

   **Example:**

   .. code-block:: rst

      .. vhs:: /_tapes/simple.tape
         :alt: A gif showing some hello-world text being typed into console.
         :name: gif-reference

         Look, a small :ref:`gif <gif-reference>`! Isn't it cute?

   .. dropdown:: Example output

      .. vhs:: /_tapes/simple.tape
         :alt: A gif showing some hello-world text being typed into console.
         :name: gif-reference

         Look, a :ref:`gif <gif-reference>`! Isn't it cute?

.. rst:directive:: .. vhs-inline::

   There's also **vhs-inline**, which lets you paste a small tape right
   into your documentation. It also works like a figure_,
   but, well, you won't be able to caption it:

   .. code-block:: rst

      .. vhs-inline::

         Type "pwd"
         Sleep 500ms
         Enter
         Sleep 500ms
         Type "ls -l"
         Sleep 500ms
         Enter
         Sleep 5s

   .. dropdown:: Example output

      .. vhs-inline::

         Set Framerate 24
         Type "pwd"
         Sleep 500ms
         Enter
         Sleep 500ms
         Type "ls -l"
         Sleep 500ms
         Enter
         Sleep 3s

.. _figure: https://docutils.sourceforge.io/docs/ref/rst/directives.html#figure


Settings
--------

Sphinx-VHS adds the following settings to ``conf.py``:

.. py:data:: vhs_min_version
   :type: str

   Minimum VHS version required to render tapes.

   Default: ``"2.0.0"``.

.. py:data:: vhs_max_version
   :type: str

   VHS version must be lower than this one.

   Default: ``"3.0.0"``.

.. py:data:: vhs_version
   :type: str | None

   Exact VHS version to use. When set, `vhs_min_version` and `vhs_max_version`
   are ignored.

   Default: `None`.

.. py:data:: vhs_ffmpeg_version
   :type: str | None

   Exact ffmpeg version to use. Can't be combined with `vhs_ffmpeg_min_version`
   or `vhs_ffmpeg_max_version`. Only recent ffmpeg builds are available
   for download.

   Default: `None`.

.. py:data:: vhs_ffmpeg_min_version
   :type: str | None

   Minimum ffmpeg version required, not limited if `None`.

   Default: `None`.

.. py:data:: vhs_ffmpeg_max_version
   :type: str | None

   ffmpeg version must be lower than this one, not limited if `None`.

   Default: `None`.

.. py:data:: vhs_cwd
   :type: bool

   Working dir for VHS runs. Affects ``Source`` commands in tapes.

   Default: documentation source dir.

.. py:data:: vhs_auto_install
   :type: bool

   Whether to install VHS in case it is missing or outdated.

   Default: `True`.

.. py:data:: vhs_auto_install_location
   :type: pathlib.Path | str

   Path where VHS binaries should be installed to.

   Default: see :func:`vhs.default_cache_path`.

.. py:data:: vhs_cleanup_delay
   :type: datetime.timedelta

   Sphinx VHS will delete unused GIFs after this period.

   Default: 1 day.

.. py:data:: vhs_n_jobs
   :type: int

   Number of parallel jobs that will be used to render tapes. Default is equal
   to whatever's passed to ``-j`` flag.

.. py:data:: vhs_n_jobs_read_the_docs
   :type: int

   Number of parallel jobs that will be used to render tapes in Read The Docs runners.
   Default is ``8``.

.. py:data:: vhs_format
   :type: str

   Format for rendering tapes, default is ``"gif"``. Can be ``"gif"``, ``"mp4"``,
   or ``"webm"``.
