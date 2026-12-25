"""Which envelope states accept each provider event, and what it does.

Deliberately versioned code rather than editable records: changing how a
signature progresses goes through code review. "transition": None means no
state change (log only, or an auxiliary field such as last_viewed_at).
"""

TERMINAL_STATES = {"signed", "declined", "withdrawn", "expired"}

EVENT_MAPPING = {
    "contract-sent-to-signer": {
        "valid_source_states": {"sent"},
        "transition": None,
    },
    "signer-viewed-the-contract": {
        "valid_source_states": {"sent", "partially_signed"},
        "transition": None,
        "side_effect": "update_last_viewed_at",
    },
    "signer-signed": {
        "valid_source_states": {"sent", "partially_signed"},
        "transition": None,  # computed from the number of signatures
        "side_effect": "increment_signed_count",
    },
    # The provider also sends "contract-withdrawn" on a refusal: received
    # first, it must not hide the refusal.
    "signer-declined": {
        "valid_source_states": {"sent", "partially_signed", "withdrawn"},
        "transition": "declined",
    },
    "contract-withdrawn": {
        "valid_source_states": {"sent", "partially_signed"},
        "transition": "withdrawn",
    },
    # E-mail or SMS not delivered: the contract stays active at the provider,
    # only an alert is raised (code in data.error_code).
    "error": {
        "valid_source_states": {"sent", "partially_signed"},
        "transition": None,
        "side_effect": "notify_delivery_error",
    },
    "contract-signed": {
        "valid_source_states": {"sent", "partially_signed"},
        "transition": "signed",
    },
    # Reminder sent by the provider: logged, no alert.
    "contract-reminder-sent-to-signer": {
        "valid_source_states": {"sent", "partially_signed"},
        "transition": None,
    },
    # What the signer sends and a human must read.
    "signer-mobile-update-request": {
        "valid_source_states": {"sent", "partially_signed"},
        "transition": None,
        "side_effect": "notify_mobile_update_request",
    },
    "sms-incoming": {
        "valid_source_states": {"sent", "partially_signed"},
        "transition": None,
        "side_effect": "notify_sms_reply",
    },
}
