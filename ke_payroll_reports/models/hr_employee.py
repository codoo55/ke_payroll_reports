# -*- coding: utf-8 -*-

from odoo import models, fields, api


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    employee_no = fields.Char(string="Internal Number")

    kra_pin = fields.Char(string="KRA PIN")

    nssf = fields.Char(string="NSSF")

    nhif = fields.Char(string="NHIF")

    account_number = fields.Char(string="Account Number")

    bank_code = fields.Char(string="Bank Code")

    bank_branch = fields.Char(string="Bank Branch")

    disability = fields.Boolean(
        string="Does Employee Have Disability?",
        help="Check this box if the employee has a disability and is registered in the Council of Persons with Disability and has a certificate of exemption from the Commissioner of Domestic Taxes."
    )

    disability_cert = fields.Char(
        string="Disability Certificate Number",
        help="Certificate number from the Council of Persons with Disability"
    )

    resident = fields.Boolean(
        string="Resident",
        help="Check this box if the employee is a resident of Kenya. Such employees are entitled to a tax relief and insurance relief (if they have any)"
    )

    emp_type = fields.Selection([
        ('primary', 'Primary'),
        ('secondary', 'Secondary')
        ],
        string="Employee Type",
        help="[primary] - Select this option if this is the primary employment for the employee. [secondary] - Select this option if this is the secondary employment for the employee. The default is [primary]"
    )

    global_income = fields.Float(
        string="Global Income (Non Full Time Director)",
        help="Please record the Global Income of a Non Full time Service director. This amount will be used in computing the taxable pay as per the law"
    )

    helb = fields.Boolean(
        string="HELB Loan",
        help="Check this box if the employee is paying HELB."
    )

    helb_rate = fields.Float(
        string="HELB Monthly Amount",
        help="When a new employee with a HELB loan is employed, you must notify HELB in writing within 3 months. They will then advise on the monthly rate. Enter the rate here."
    )

    # Pension fields
    pension = fields.Boolean(
        string="Has Pension Contribution",
        help="Check if employee contributes to a pension/provident fund"
    )

    pen_contrib = fields.Float(
        string="Monthly Pension Contribution",
        help="Monthly pension/provident fund contribution amount"
    )

    # Housing benefit fields (moved from hr.contract)
    house = fields.Boolean(
        string="Housing Benefit",
        help="Check if employee receives housing benefit"
    )

    house_type = fields.Selection([
        ('own', "Employer's Owned House"),
        ('rented', "Employer's Rented House"),
        ('agric', "Agriculture Farm"),
        ('director', "House to Non Full Time Service Director")
    ], string="Housing Type")

    rent = fields.Float(
        string="Rent/Market Value",
        help="Rent of house or its market value"
    )

    rent_recovered = fields.Float(
        string="Rent Recovered",
        help="Rent recovered from employee"
    )

    # Car benefit fields (moved from hr.contract)
    car = fields.Boolean(
        string="Car Benefit",
        help="Check if employee receives car benefit"
    )

    # Basic salary (moved from contract.wage)
    wage = fields.Float(
        string="Basic Salary",
        help="Employee's basic monthly salary"
    )

    @api.model
    def default_get(self, fields_list):
        defaults = super().default_get(fields_list)
        defaults['emp_type'] = 'primary'  # Set default dynamically
        defaults['resident'] = True  # Most employees are residents
        return defaults
