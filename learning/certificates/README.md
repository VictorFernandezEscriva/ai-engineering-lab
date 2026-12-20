# Certificate and Badge Handling

Prefer an issuer-hosted public credential URL and an official verification URL. Keep the associated course ID, issuer, credential type, earned date and optional local path in the **[earned-credential record in COURSES.md](../COURSES.md#earned-credentials)**. This file describes handling only; it is not a second registry.

Consult the tracker for actual awards. Do not infer an award from course completion, an available certificate, a passing internal experiment or a quiz result.

## Local Files and Privacy

The repository may be public. Certificates and screenshots can contain full names, email addresses, IDs or other personal information. Use a local file only when needed and keep it private by default.

The root `.gitignore` ignores **everything under `/learning/certificates/` except this README**, including nested folders. Ignore rules prevent accidental ordinary staging; they do not remove already tracked files or prevent force-adding. Do not force-add credentials. Publication of any file or public personal verification link requires explicit learner approval.

Suggested file convention, only after receipt:

```text
<course-id>_<credential-kind>_<YYYY-MM-DD>.<original-extension>
```

Use a short kind such as `fundamentals`, `completion` or `badge`; use the actual earned date and original file format. Avoid names, email addresses, student IDs and invented dates in filenames. No PDF, PNG, JPG or other placeholder is created in advance.

If an official public credential is unavailable, record an ignored local path in `COURSES.md`. If the Markdown itself will be public, keep private verification URLs/identifiers out of it; leave those fields blank and note that evidence is held locally. `Not obtained` and a blank field are valid states, not a reason to fabricate a link.

## Future Credential Template

Copy the empty template from [COURSES.md](../COURSES.md#earned-credentials) into that same section only when a real award exists. It records:

- Associated course ID and completed scope.
- Issuing organization and exact credential title/type.
- Actual date earned.
- Official public credential URL and verification URL, when available and approved for publication.
- Optional ignored local file path.

Check issuer authenticity and that the credential belongs to the learner. A course information page is not a personal credential URL. Completing a course and receiving a certificate/badge remain independent manual actions.
