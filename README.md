# Python Module 08

<p align="center">
  <a href="#readme">English</a> | <a href="#readme-日本語">日本語</a>
</p>

---

<a id="readme"></a>
<details open>
  <summary><b>English</b></summary>

  ## what's learned?
  `sys`, `os`, `site`, `venv`, `pandas`, `numpy`, `matplotlib`, `pip`, `Poetry`, `requirements.txt`, `pyproject.toml`

  ## ex0
  ### keywords
  `sys`, `os`, `site`, `venv`

  ### sys module
  A Python prefix is the base directory of a Python installation.
  It’s the root path used to locate libraries, packages, and runtime files.

`sys.prefix`: A string giving the site-specific directory prefix where the platform independent Python files are installed; on Unix, the default is `/usr/local`. When running under a virtual environment, `prefix` and `exec_prefix` are now set to the virtual environment prefix by the _path initialization_, instead of site. This means that prefix and exec_prefix always point to the virtual environment, even when site is disabled (-S).

`sys.base_prefix`: the prefix of the “real” Python installation before a virtual environment.

| Name              | Meaning                                          | Main use                     | Behavior in venv                  |
| ----------------- | ------------------------------------------------ | ---------------------------- | --------------------------------- |
| `sys.prefix`      | Base directory of the current Python environment | Library/package lookup       | Points to the virtual environment |
| `sys.base_prefix` | Base directory of the original Python install    | Detect/reference base Python | Stays unchanged                   |
| `sys.exec_prefix` | Base directory for platform-dependent binaries   | Extension modules/binaries   | Usually same as `prefix`          |


## ex1
### keywords
`pandas`, `numpy`, `matplotlib`, `pip`, `Poetry`, `requirements.txt`, `pyproject.toml`

### pandas

## ex2
### keywords
`.env`, `.gitignore`, **hardcoded secrets**

### hardcoded secrets

---

<a id="readme-日本語"></a>
<details>
  <summary><b>日本語</b></summary>

  ## 概要
  日本語テキスト...

  ## インストール
  日本語テキスト...
</details>