# ============================================================
# DEC-012: PaySpace API v2.0 uses SINGULAR entity names.
# The published payspace-sdk==0.1.1 has 5 incorrect plural/path endpoints.
# This cell patches them at runtime until SDK 0.1.2 is released.
#
# Fix also committed to:
# Payspace Handover Dev/sdk-patches/payspace_sdk/payspace_sdk
#
# DEC-007:
# JobManagement endpoint confirmed live in v2.0
# (38 columns, self-referencing hierarchy structure)
# ============================================================

import types


def _patched_get_employee_skills(self, company_id: int):
    """
    Fix: EmployeeSkills -> EmployeeSkill
    (singular, no /all)
    """
    endpoint = f"{company_id}/EmployeeSkill"
    return self._make_request(endpoint).get("value", [])


def _patched_get_employee_qualifications(self, company_id: int):
    """
    Fix: EmployeeQualifications -> EmployeeQualification/all
    (includes terminated employees)
    """
    endpoint = f"{company_id}/EmployeeQualification/all"
    return self._make_request(endpoint).get("value", [])


def _patched_get_employee_custom_forms(self, company_id: int):
    """
    Fix: EmployeeCustomForms -> EmployeeCustomForm
    (singular)
    """
    endpoint = f"{company_id}/EmployeeCustomForm"
    return self._make_request(endpoint).get("value", [])


def _patched_get_company_custom_forms(self, company_id: int):
    """
    Fix: CompanyCustomForms -> CompanyCustomForm
    (singular)
    """
    endpoint = f"{company_id}/CompanyCustomForm"
    return self._make_request(endpoint).get("value", [])


def _patched_get_currency_exchange_rates(self, company_id: int):
    """
    Fix:
    CompanyGroupExchangeRate/company/{company_id}
        ->
    {company_id}/CompanyGroupExchangeRate
    """
    endpoint = f"{company_id}/CompanyGroupExchangeRate"
    return self._make_request(endpoint).get("value", [])


def _patched_get_job_management(self, company_id: int):
    """
    DEC-007:
    JobManagement endpoint confirmed live in v2.0.

    Endpoint:
        /{companyId}/JobManagement
    """
    endpoint = f"{company_id}/JobManagement"
    return self._make_request(endpoint).get("value", [])


# ------------------------------------------------------------
# Apply monkey-patches to existing client instance
# ------------------------------------------------------------

client.get_employee_skills = types.MethodType(
    _patched_get_employee_skills,
    client,
)

client.get_employee_qualifications = types.MethodType(
    _patched_get_employee_qualifications,
    client,
)

client.get_employee 