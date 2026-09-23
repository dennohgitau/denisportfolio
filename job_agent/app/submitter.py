from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

from .models import JobPosting


@dataclass(slots=True)
class SubmitResult:
    status: str
    reason: str
    evidence_path: str | None


@dataclass(slots=True)
class ApplicantProfile:
    name: str
    email: str
    phone: str
    location: str


class BrowserSubmitter:
    BREEZY_HIDDEN_VALIDATION_STATUS = "failed_interaction_breezy_hidden_validation"

    def __init__(self, artifacts_dir: Path, applicant: ApplicantProfile):
        self.artifacts_dir = artifacts_dir
        self.applicant = applicant
        self.artifacts_dir.mkdir(parents=True, exist_ok=True)

    def submit(self, posting: JobPosting, cv_path: Path, cover_note: str) -> SubmitResult:
        timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        evidence_file = self.artifacts_dir / f"{self._safe_name(posting.company)}_{timestamp}.png"

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto(posting.apply_url, wait_until="domcontentloaded", timeout=45000)
                self._route_myjobmag_to_outbound_apply(page)
                self._open_host_application_form(page)
                self._fill_host_specific_fields(page, cover_note)
                self._attach_host_specific_files(page, cv_path)

                # Generic ATS field attempts. This is intentionally conservative.
                self._fill_if_exists(page, 'input[type="email"]', self.applicant.email)
                self._fill_if_exists(page, 'input[name*="email"]', self.applicant.email)
                self._fill_if_exists(page, 'input[name*="name"]', self.applicant.name)
                self._fill_if_exists(page, 'input[placeholder*="full name" i]', self.applicant.name)
                self._fill_if_exists(page, 'input[autocomplete="name"]', self.applicant.name)
                self._fill_if_exists(page, 'input[name*="phone"]', self.applicant.phone)
                self._fill_if_exists(page, 'input[name*="mobile"]', self.applicant.phone)
                self._fill_if_exists(page, 'input[type="tel"]', self.applicant.phone)
                self._fill_if_exists(page, 'input[name="address"]', self.applicant.location)
                self._fill_if_exists(page, 'input[placeholder="Address"]', self.applicant.location)
                self._fill_if_exists(page, 'textarea[name*="cover"]', cover_note)
                self._attach_if_exists(page, 'input[type="file"][name*="resume" i]', cv_path)
                self._attach_if_exists(page, 'input[type="file"]', cv_path)
                self._check_if_exists(page, 'input[type="checkbox"][name*="privacy" i]')
                self._check_if_exists(page, 'input[type="checkbox"][name*="consent" i]')
                self._check_if_exists(page, 'input[type="checkbox"][id*="privacy" i]')
                self._check_if_exists(page, 'input[type="checkbox"]')

                if self._is_breezy(page) and self._count_attached_files(page, "#main-attachment") == 0:
                    page.screenshot(path=str(evidence_file), full_page=True)
                    browser.close()
                    return SubmitResult(
                        status="failed",
                        reason="Resume not attached on Breezy form.",
                        evidence_path=str(evidence_file),
                    )

                missing_required = self._count_visible_required_missing(page)
                if missing_required > 0:
                    page.screenshot(path=str(evidence_file), full_page=True)
                    browser.close()
                    return SubmitResult(
                        status="failed",
                        reason=f"Required fields missing before submit ({missing_required}).",
                        evidence_path=str(evidence_file),
                    )

                submitted = self._click_submit_if_known(page)
                page.wait_for_timeout(1500)
                try:
                    has_validation_error = self._has_validation_error(page)
                except Exception:
                    has_validation_error = True
                if has_validation_error:
                    is_breezy = self._is_breezy(page)
                    attached_files = self._count_attached_files(page, "#main-attachment") if is_breezy else 0
                    page.screenshot(path=str(evidence_file), full_page=True)
                    browser.close()
                    if is_breezy and missing_required == 0 and attached_files > 0:
                        return SubmitResult(
                            status=self.BREEZY_HIDDEN_VALIDATION_STATUS,
                            reason="Breezy hidden validation blocked submission after visible required fields were filled.",
                            evidence_path=str(evidence_file),
                        )
                    return SubmitResult(
                        status="failed",
                        reason="Form validation errors detected after submit click.",
                        evidence_path=str(evidence_file),
                    )
                page.screenshot(path=str(evidence_file), full_page=True)
                browser.close()
        except PlaywrightTimeoutError:
            return SubmitResult(status="failed", reason="Timed out opening or interacting with apply page.", evidence_path=str(evidence_file) if evidence_file.exists() else None)
        except Exception as exc:
            return SubmitResult(status="failed", reason=f"Unexpected browser error: {exc}", evidence_path=str(evidence_file) if evidence_file.exists() else None)

        if submitted:
            return SubmitResult(status="submitted", reason="Known submit selector triggered successfully.", evidence_path=str(evidence_file))
        return SubmitResult(status="failed", reason="No trusted submit selector matched.", evidence_path=str(evidence_file))

    @staticmethod
    def _route_myjobmag_to_outbound_apply(page) -> None:
        host = urlparse(page.url).netloc.lower()
        if "myjobmag.co.ke" not in host:
            return

        # Prefer external "Method of Application" targets over in-page relay forms.
        external_apply_link = None
        candidates = page.locator("a")
        count = min(candidates.count(), 200)
        for i in range(count):
            link = candidates.nth(i)
            href = (link.get_attribute("href") or "").strip()
            text = (link.inner_text() or "").lower()
            if not href or href.startswith("#"):
                continue
            if "myjobmag.co.ke" in href:
                continue
            if "apply" in text or any(domain in href for domain in ("workable.com", "breezy.hr", "csod.com", "greenhouse.io", "lever.co")):
                external_apply_link = href
                break

        if external_apply_link:
            page.goto(external_apply_link, wait_until="domcontentloaded", timeout=45000)

    @staticmethod
    def _open_host_application_form(page) -> None:
        host = urlparse(page.url).netloc.lower()
        host_selectors: dict[str, list[str]] = {
            "apply.workable.com": [
                'a[data-ui="job-apply-button"]',
                'button[data-ui="job-apply-button"]',
                'button:has-text("Apply for this job")',
            ],
            "palladium.csod.com": [
                'button:has-text("Apply")',
                'a:has-text("Apply")',
                'button[id*="apply"]',
                'a[id*="apply"]',
            ],
        }
        for domain, selectors in host_selectors.items():
            if host == domain or host.endswith(f".{domain}"):
                BrowserSubmitter._click_first_available(page, selectors)
                page.wait_for_timeout(1200)
                break

    def _fill_host_specific_fields(self, page, cover_note: str) -> None:
        host = urlparse(page.url).netloc.lower()
        if host == "turaco.breezy.hr" or host.endswith(".breezy.hr"):
            self._fill_breezy_structured_sections(page)
            self._fill_if_exists(page, 'input[name="name"]', self.applicant.name)
            self._fill_if_exists(page, 'input[placeholder*="full name" i]', self.applicant.name)
            self._fill_if_exists(page, 'input[name="email"]', self.applicant.email)
            self._fill_if_exists(page, 'input[name="phone"]', self.applicant.phone)
            self._fill_if_exists(page, 'input[placeholder*="phone" i]', self.applicant.phone)
            self._fill_if_exists(page, 'input[name="address"]', self.applicant.location)
            self._fill_if_exists(page, 'input[placeholder*="desired salary" i]', "250000")
            self._fill_if_exists(page, 'textarea[name="summary"]', cover_note)
            self._fill_if_exists(page, 'textarea[name="cover_letter"]', cover_note)
            notes = page.locator("textarea")
            if notes.count() > 0 and notes.nth(0).is_visible():
                notes.nth(0).fill(cover_note)
            if notes.count() > 1 and notes.nth(1).is_visible():
                notes.nth(1).fill(cover_note)
            self._check_if_exists(page, 'input[type="checkbox"][name*="privacy" i]')

    def _attach_host_specific_files(self, page, cv_path: Path) -> None:
        if self._is_breezy(page):
            # Prefer the visible resume upload button so Angular form state updates.
            upload_btn = page.locator('button:has-text("Upload Resume"), a:has-text("Upload Resume")').first
            if upload_btn.count() > 0:
                try:
                    with page.expect_file_chooser(timeout=3500) as chooser_info:
                        upload_btn.click(timeout=3500)
                    chooser_info.value.set_files(str(cv_path))
                    page.wait_for_timeout(600)
                except PlaywrightTimeoutError:
                    pass
            self._attach_if_exists(page, "#main-attachment", cv_path)

    @staticmethod
    def _fill_breezy_structured_sections(page) -> None:
        # Breezy often enforces experience/education rows. Add one position and two education rows.
        for action in ("Add Position", "Add Education", "Add Education"):
            BrowserSubmitter._click_text_action(page, action)
            page.wait_for_timeout(350)

        BrowserSubmitter._fill_visible_fields(
            page,
            'input[placeholder="Company"]',
            ["The Monarch Insurance Company", "Freelance Client Delivery"],
        )
        BrowserSubmitter._fill_visible_fields(
            page,
            'input[placeholder="Title"]',
            ["Head of IT", "Full-Stack Developer & Support DevOps Engineer"],
        )
        BrowserSubmitter._fill_visible_fields(
            page,
            'input[placeholder="School"]',
            ["Multimedia University of Kenya", "Udacity Nanodegree Program"],
        )
        BrowserSubmitter._fill_visible_fields(
            page,
            'input[placeholder="Field of Study"]',
            ["Computer Technology", "AWS Business Intelligence Engineering"],
        )

        date_inputs = page.locator('input[type="date"]')
        date_count = date_inputs.count()
        defaults = [
            "2026-08-01",
            "2026-09-01",  # present role; form often requires an end date
            "2023-12-01",
            "2024-07-01",
            "2017-09-01",
            "2021-12-01",
            "2025-08-01",
            "2025-11-01",
        ]
        for i in range(min(date_count, len(defaults))):
            field = date_inputs.nth(i)
            if field.is_visible() and field.is_enabled() and defaults[i]:
                field.fill(defaults[i])

    @staticmethod
    def _click_text_action(page, action_text: str) -> None:
        selectors = [
            f'a:has-text("{action_text}")',
            f'button:has-text("{action_text}")',
            f'text={action_text}',
        ]
        for selector in selectors:
            try:
                target = page.locator(selector).first
                if target.count() > 0:
                    target.click(timeout=2000, force=True)
                    return
            except Exception:
                continue
        try:
            page.evaluate(
                """(text) => {
                    const el = Array.from(document.querySelectorAll('a,button'))
                      .find(n => (n.textContent || '').includes(text));
                    if (el) el.click();
                }""",
                action_text,
            )
        except Exception:
            pass

    @staticmethod
    def _fill_visible_fields(page, selector: str, values: list[str]) -> None:
        locator = page.locator(selector)
        if locator.count() == 0:
            return
        visible = []
        for i in range(locator.count()):
            field = locator.nth(i)
            if field.is_visible() and field.is_enabled():
                visible.append(field)
        for i, value in enumerate(values):
            if i >= len(visible):
                break
            field = visible[i]
            input_type = (field.get_attribute("type") or "").lower()
            is_iso_date = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value))
            if input_type in {"date", "datetime-local"} and not is_iso_date:
                continue
            if input_type in {"checkbox", "radio", "file"}:
                continue
            field.fill(value)

    @staticmethod
    def _fill_if_exists(page, selector: str, value: str) -> None:
        if not value.strip():
            return
        locator = page.locator(selector)
        count = locator.count()
        if count == 0:
            return
        for i in range(count):
            candidate = locator.nth(i)
            if candidate.is_visible() and candidate.is_enabled():
                candidate.fill(value)
                return
        locator.first.fill(value)

    @staticmethod
    def _check_if_exists(page, selector: str) -> None:
        locator = page.locator(selector)
        count = locator.count()
        if count == 0:
            return
        for i in range(count):
            candidate = locator.nth(i)
            if candidate.is_visible() and candidate.is_enabled() and not candidate.is_checked():
                candidate.check(force=True)
                return

    @staticmethod
    def _attach_if_exists(page, selector: str, file_path: Path) -> None:
        if not file_path.exists():
            return
        locator = page.locator(selector)
        count = locator.count()
        if count == 0:
            return
        for i in range(count):
            candidate = locator.nth(i)
            try:
                candidate.set_input_files(str(file_path))
                return
            except Exception:
                continue

    @staticmethod
    def _click_submit_if_known(page) -> bool:
        host = urlparse(page.url).netloc.lower()
        host_submit_selectors: dict[str, list[str]] = {
            "apply.workable.com": [
                'button[data-ui="application-form-submit-button"]',
                'button:has-text("Submit application")',
                'button:has-text("Submit")',
            ],
            "palladium.csod.com": [
                'button:has-text("Submit Application")',
                'button:has-text("Apply")',
                'button[id*="submit"]',
            ],
        }
        for domain, selectors in host_submit_selectors.items():
            if host == domain or host.endswith(f".{domain}"):
                if BrowserSubmitter._click_first_available(page, selectors):
                    return True

        selectors = [
            'button[type="submit"]',
            'input[type="submit"]',
            'button[data-ui="submit-application"]',
            'button[aria-label*="Submit"]',
            'button:has-text("Apply")',
            'a:has-text("Apply Now")',
            'a:has-text("Apply")',
            'button:has-text("Continue")',
        ]
        return BrowserSubmitter._click_first_available(page, selectors)

    @staticmethod
    def _click_first_available(page, selectors: list[str]) -> bool:
        for selector in selectors:
            locator = page.locator(selector).first
            if locator.count() > 0:
                # Many application forms trigger client-side handlers or pending
                # navigation states; avoid hanging the worker on navigation wait.
                locator.click(no_wait_after=True, timeout=4000)
                return True
        return False

    @staticmethod
    def _count_visible_required_missing(page) -> int:
        return int(
            page.evaluate(
                """
                () => {
                  const fields = Array.from(
                    document.querySelectorAll('input[required], textarea[required], select[required]')
                  ).filter(el => {
                    const style = window.getComputedStyle(el);
                    return style.display !== 'none' && style.visibility !== 'hidden';
                  });
                  let missing = 0;
                  for (const el of fields) {
                    const type = (el.getAttribute('type') || '').toLowerCase();
                    if (type === 'checkbox' || type === 'radio') {
                      if (!el.checked) missing += 1;
                      continue;
                    }
                    if (!String(el.value || '').trim()) missing += 1;
                  }
                  return missing;
                }
                """
            )
        )

    @staticmethod
    def _has_validation_error(page) -> bool:
        return bool(
            page.evaluate(
                """
                () => {
                  const bad = document.querySelectorAll(
                    '[aria-invalid="true"], .error, .errors, .invalid, .field_with_errors, .help.is-danger'
                  );
                  return bad.length > 0;
                }
                """
            )
        )

    @staticmethod
    def _count_attached_files(page, selector: str) -> int:
        locator = page.locator(selector)
        if locator.count() == 0:
            return 0
        return int(
            page.evaluate(
                """(s) => {
                    const el = document.querySelector(s);
                    return el && el.files ? el.files.length : 0;
                }""",
                selector,
            )
        )

    @staticmethod
    def _is_breezy(page) -> bool:
        host = urlparse(page.url).netloc.lower()
        return host == "turaco.breezy.hr" or host.endswith(".breezy.hr")

    @staticmethod
    def _safe_name(text: str) -> str:
        return re.sub(r"[^a-zA-Z0-9_-]+", "_", text.strip().lower())[:48]
