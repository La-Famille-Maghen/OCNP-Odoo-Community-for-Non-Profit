import {PaymentForm} from "@payment/interactions/payment_form";
import {patch} from "@web/core/utils/patch";
import {patchDynamicContent} from "@web/public/utils";

const ADDRESS = ["street", "zip", "city"];

patch(PaymentForm.prototype, {
  setup() {
    super.setup();
    patchDynamicContent(this.dynamicContent, {
      'input[name="donation_receipt"]': {
        "t-on-change": this.toggleDonationReceipt.bind(this),
      },
    });
  },

  /**
   * Ask for the postal address only to who wants a receipt.
   *
   * @param {Event} ev
   * @returns {void}
   */
  toggleDonationReceipt(ev) {
    this.el
      .querySelector(".o_donation_receipt_address")
      .classList.toggle("d-none", !ev.target.checked);
  },

  _donationReceiptRequested() {
    return this.el.querySelector('input[name="donation_receipt"]')?.checked;
  },

  /**
   * @override method from @payment/interactions/payment_form
   * @private
   */
  async _initiatePaymentFlow() {
    if (this._donationReceiptRequested()) {
      const missing = ADDRESS.map((name) => {
        const field = this.el.querySelector(`input[name="donation_${name}"]`);
        field.classList.toggle("is-invalid", !field.value.trim());
        return field.value.trim() ? null : field;
      }).filter(Boolean);
      if (missing.length) {
        missing[0].focus();
        this._enableButton();
        return;
      }
    }
    await super._initiatePaymentFlow(...arguments);
  },

  /**
   * @override method from @payment/interactions/payment_form
   * @private
   * @returns {Object} The extended transaction route params.
   */
  _prepareTransactionRouteParams() {
    const params = super._prepareTransactionRouteParams(...arguments);
    if (!this._donationReceiptRequested()) {
      return params;
    }
    const address = Object.fromEntries(
      ADDRESS.map((name) => [
        name,
        this.el.querySelector(`input[name="donation_${name}"]`).value,
      ])
    );
    return {...params, donation_receipt_address: address};
  },
});
