#!/usr/bin/env python3
"""Print a local HTML issue using Chromium and verify the generated PDF."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def find_browser(explicit):
    if explicit:
        executable = shutil.which(explicit)
        if executable:
            return executable
        raise SystemExit(f'Browser executable not found: {explicit}')

    candidates = (
        'chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable',
        'chrome', 'msedge',
        '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
        '/Applications/Chromium.app/Contents/MacOS/Chromium',
        '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    )
    for candidate in candidates:
        executable = shutil.which(candidate)
        if executable:
            return executable
    raise SystemExit('Install Chrome or Chromium, or pass --browser /path/to/executable.')


def page_count(pdfinfo, path):
    result = subprocess.run(
        [pdfinfo, str(path)], check=True, capture_output=True, text=True,
        timeout=30, env={**os.environ, 'LC_ALL': 'C'},
    )
    match = re.search(r'^Pages:\s+(\d+)\s*$', result.stdout, re.MULTILINE)
    if not match:
        raise RuntimeError('Could not read a page count from pdfinfo.')
    return int(match[1])


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError('Expected a positive integer.')
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('html', type=Path)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--expect-pages', type=positive_int)
    parser.add_argument('--browser', help='Chrome or Chromium executable')
    parser.add_argument('--timeout', type=positive_int, default=90)
    args = parser.parse_args()

    source, output = args.html.resolve(), args.pdf.resolve()
    if not source.is_file():
        parser.error(f'HTML source does not exist: {source}')
    if source.suffix.lower() not in {'.html', '.htm'} or output.suffix.lower() != '.pdf':
        parser.error('Use an .html or .htm source and a .pdf output.')
    pdfinfo = shutil.which('pdfinfo')
    if not pdfinfo:
        parser.error('Install Poppler and make pdfinfo available on PATH.')
    browser = find_browser(args.browser)

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix='magazine-render-', dir=output.parent) as directory:
        work = Path(directory)
        pdf = work / 'issue.pdf'
        flags = [
            browser, '--headless', '--no-first-run', '--disable-extensions',
            '--no-pdf-header-footer', f'--user-data-dir={work / "profile"}',
            f'--print-to-pdf={pdf}', source.as_uri(),
        ]
        result = subprocess.run(flags, capture_output=True, text=True, timeout=args.timeout)
        if result.returncode or not pdf.is_file():
            detail = result.stderr.strip()[-1500:]
            raise RuntimeError(f'Chromium did not produce a PDF. {detail}')
        count = page_count(pdfinfo, pdf)
        if args.expect_pages is not None and count != args.expect_pages:
            raise RuntimeError(f'Expected {args.expect_pages} pages, got {count}. Output was not replaced.')
        pdf.replace(output)
    print(f'{output} ({count} pages)')


if __name__ == '__main__':
    try:
        main()
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print(f'Export failed: {error}', file=sys.stderr)
        sys.exit(1)
