---
# Career kit configuration.
# Copy this file to the root of your career folder and edit the values.
# Every career-kit skill reads it from there. Missing keys use the defaults shown.

name: "Your Name"                  # as it appears on your CV
post_nominals: ""                  # e.g. ", MBA" or ", CFA"; leave empty if none
post_nominals_rule: "when-relevant" # always | never | when-relevant (only when the JD asks for that qualification)

folders:
  master: 00_Master
  applications: 01_Applications
  inbox: 02_Job_Descriptions_Inbox
  archive: 03_Archive
  admin: 99_Admin

vault_file: 00_Master/experience-vault.md   # the canonical experience file
master_cv: 00_Master/master-cv.docx
final_cv_name: "<Your Name> - CV - YYYY-MM.docx"   # month sent; " v2" added for a second in one month
snapshot_name: "master-cv_YYYY-MM-DD_<label>.docx" # archived copies of the master

page_limit: 2                      # application CV, pages
cover_letter_words: 350            # 400 is allowed for senior roles
spelling: british                  # british | american
letter_conventions: uk             # uk | us

publish_default: private           # private | public; untagged vault items follow this
public_site:                       # used only by public-web-cv; leave blank if you have no site
  url: ""                          # e.g. https://example.com
  cv_url: ""                       # e.g. https://example.com/cv.md
  project_link_prefix: ""          # e.g. https://example.com/#projects/
  profiles: []                     # e.g. [https://www.linkedin.com/in/your-handle/, https://github.com/your-handle]
---

# Standing preferences

Checked by cv-tailor (all) and cover-letter-writer (where they apply). Delete a line to switch it off, or add your own.

- Positive promotion wording: "promoted to <title>", never wording framed around the previous grade.
- First-time reader: every project says what it is, who uses it and what problem it solves, with no unexplained internal codenames.
- Qualifiers stay next to claims: testing status, deployment scope and "expected" labels sit in the same bullet or sentence as the claim.
- Expected savings stay separate from realised outcomes: never add them together, never describe an expected saving in the past tense.
- Selection, not repetition: cut repeated or less relevant projects; the detail stays in the vault.

# Employers not to name

List any employer that must never appear in a folder name, file name, document text or document metadata (for example under an NDA), with the generic description to use instead. This section is private: no skill copies it anywhere.

- (none)
