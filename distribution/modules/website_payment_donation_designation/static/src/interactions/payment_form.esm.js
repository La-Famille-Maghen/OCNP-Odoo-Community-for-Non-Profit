import {patch} from "@web/core/utils/patch";

import {PaymentForm} from "@payment/interactions/payment_form";

patch(PaymentForm.prototype, {
  /**
   * Send what the donor chose with the donation transaction.
   *
   * @override method from @payment/interactions/payment_form
   * @private
   * @returns {Object} The extended transaction route params.
   */
  _prepareTransactionRouteParams() {
    const params = super._prepareTransactionRouteParams(...arguments);
    const designationEl = this.el.querySelector(
      'select[name="donation_designation_id"]'
    );
    return designationEl && designationEl.value
      ? {...params, donation_designation_id: parseInt(designationEl.value)}
      : params;
  },
});
