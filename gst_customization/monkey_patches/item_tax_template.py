import india_compliance.gst_india.overrides.item_tax_template as original


def custom_validate_zero_tax_options(doc):
    # Allow Taxable + 0% GST

    if doc.gst_treatment != "Taxable":
        doc.gst_rate = 0
        return

    # Skip standard validation
    return


# Monkey Patch
original.validate_zero_tax_options = custom_validate_zero_tax_options