"""Scénarios d'usage d'une association, joués dans « odoo shell » avec le compte administrateur.

Lancé par tester_installation.py sur la base qui réunit tout. Chaque scénario est annulé après coup :
la base reste telle quelle. Une ligne « SCENARIO » par résultat. Ils prouvent qu'un enchaînement
aboutit depuis le code, pas que les écrans sont commodes ni que les droits de chaque rôle sont justes.

Un scénario peut réussir « avec réserve » : il a fallu une manipulation de plus qu'attendu. La réserve
disparaît d'elle-même quand la cause est corrigée.
"""
import json
import traceback

from odoo import Command, fields
from odoo.tests import Form

env = env(user=env.ref("base.user_admin"))  # noqa: F821 (fourni par odoo shell)
today = fields.Date.today()
SCENARIOS = []


def scenario(label):
    def register(function):
        SCENARIOS.append((label, function))
        return function

    return register


def member(name="Personne d'essai"):
    return env["res.partner"].create({"name": name, "email": "essai@example.org"})


def product(name, price, **values):
    return env["product.product"].create(
        {"name": name, "type": "service", "list_price": price, "taxes_id": [Command.clear()], **values}
    )


def category(name):
    """Catégorie d'articles du plan comptable des associations, si le module est installé."""
    record = env.ref(f"l10n_fr_association.product_category_{name}", raise_if_not_found=False)
    return {"categ_id": record.id} if record else {}


def invoice_for(partner, item, price):
    move = env["account.move"].create(
        {
            "move_type": "out_invoice",
            "partner_id": partner.id,
            "invoice_date": today,
            "invoice_line_ids": [Command.create({"product_id": item.id, "price_unit": price, "tax_ids": [Command.clear()]})],
        }
    )
    move.action_post()
    return move


def pay(move):
    wizard = env["account.payment.register"].with_context(active_model="account.move", active_ids=move.ids).create({})
    wizard._create_payments()
    assert move.payment_state in ("paid", "in_payment"), f"état du paiement : {move.payment_state}"


def income_reserve(move, expected):
    """Une association attend des comptes propres aux dons (754) et aux cotisations (756)."""
    account = move.invoice_line_ids[:1].account_id
    if not account.code.startswith(expected):
        return f"enregistré au compte {account.code} « {account.name} » au lieu d'un compte {expected}"
    return None


@scenario("Adhésion : la cotisation validée fait de la personne un membre")
def adhesion():
    grade = env["res.partner.grade"].create({"name": "Membre d'essai"})
    item = product(
        "Cotisation d'essai", 20, service_tracking="partnership", grade_id=grade.id, **category("membership")
    )
    partner = member()
    order = env["sale.order"].create({"partner_id": partner.id, "order_line": [Command.create({"product_id": item.id})]})
    order.action_confirm()
    assert partner.grade_id == grade, "le niveau de membre n'est pas attribué"
    move = order._create_invoices()
    move.action_post()
    pay(move)
    assert move.amount_total == 20, f"montant : {move.amount_total}"
    return income_reserve(move, "756")


@scenario("Don : facture, paiement et écriture comptable")
def don():
    move = invoice_for(member(), product("Don d'essai", 50, **category("donation")), 50)
    pay(move)
    assert sum(move.line_ids.mapped("debit")) == sum(move.line_ids.mapped("credit")) == 50
    return income_reserve(move, "754")


@scenario("Don régulier : un abonnement produit sa facture")
def don_regulier():
    template = env["sale.subscription.template"].create(
        {"name": "Don mensuel d'essai", "recurring_rule_type": "months", "recurring_interval": 1}
    )
    pricelist = env["product.pricelist"].create({"name": "Tarif d'essai"})
    item = product("Don mensuel d'essai", 10, **category("donation"))

    def invoice_once():
        subscription = env["sale.subscription"].create(
            {
                "partner_id": member().id,
                "template_id": template.id,
                "pricelist_id": pricelist.id,
                "sale_subscription_line_ids": [Command.create({"product_id": item.id})],
            }
        )
        subscription.action_start_subscription()
        subscription.generate_invoice()
        invoice = subscription.invoice_ids
        assert len(invoice) == 1 and invoice.amount_total == 10, f"factures : {invoice.mapped('amount_total')}"
        return invoice

    try:
        with env.cr.savepoint():
            return income_reserve(invoice_once(), "754")
    except Exception:
        env.invalidate_all()
        item.property_account_income_id = item.product_tmpl_id.get_product_accounts()["income"]
        invoice_once()
        return "le compte de produit doit être renseigné sur l'article (défaut de subscription_oca, OCA/contract n° 1511)"


@scenario("Relevé bancaire : une ligne se rapproche d'une facture")
def rapprochement():
    reserve = None
    if not env.user.has_group("account.group_account_basic"):
        env.user.sudo().write({"group_ids": [Command.link(env.ref("account_group_treasurer.group_treasurer").id)]})
        reserve = "même l'administrateur doit d'abord recevoir le rôle « Trésorier »"
    partner = member()
    move = invoice_for(partner, product("Cotisation d'essai", 20, **category("membership")), 20)
    journal = env["account.journal"].search([("type", "=", "bank")], limit=1)
    line = env["account.bank.statement.line"].create(
        {"journal_id": journal.id, "date": today, "amount": 20, "partner_id": partner.id, "payment_ref": "Virement d'essai"}
    )
    if not line.is_reconciled:
        receivable = move.line_ids.filtered(lambda item: item.account_id.account_type == "asset_receivable")
        with Form(line, view="account_reconcile_oca.bank_statement_line_form_reconcile_view") as form:
            form.add_account_move_line_id = receivable
        line.reconcile_bank_line()
    assert line.is_reconciled, "ligne non rapprochée"
    assert move.payment_state in ("paid", "in_payment"), f"état de la facture : {move.payment_state}"
    return reserve


@scenario("Événement : inscriptions puis présence")
def evenement():
    event = env["event.event"].create(
        {
            "name": "Assemblée d'essai",
            "date_begin": fields.Datetime.now(),
            "date_end": fields.Datetime.add(fields.Datetime.now(), hours=2),
            "seats_limited": True,
            "seats_max": 2,
            "event_mail_ids": [Command.clear()],
        }
    )
    first = env["event.registration"].create({"event_id": event.id, "partner_id": member("A").id})
    env["event.registration"].create({"event_id": event.id, "partner_id": member("B").id})
    assert event.seats_available == 0, f"places restantes : {event.seats_available}"
    first.action_set_done()
    assert event.seats_used == 1, f"présents : {event.seats_used}"


@scenario("Mission bénévole : suivie d'une étape à l'autre")
def mission():
    open_stage = env["project.task.type"].create({"name": "À pourvoir"})
    done_stage = env["project.task.type"].create({"name": "Terminée"})
    project = env["project.project"].create(
        {"name": "Missions d'essai", "type_ids": [Command.set((open_stage + done_stage).ids)]}
    )
    task = env["project.task"].create({"name": "Mission d'essai", "project_id": project.id})
    assert task.stage_id == open_stage, f"étape de départ : {task.stage_id.name}"
    task.write({"stage_id": done_stage.id, "state": "1_done"})
    assert task.state == "1_done" and task.stage_id == done_stage
    # Un bénévole sans compte interne ouvre et modifie la mission qu'on lui partage.
    partner = member("Bénévole d'essai")
    volunteer = env["res.users"].with_context(no_reset_password=True).create(
        {
            "login": "benevole.essai",
            "partner_id": partner.id,
            "group_ids": [Command.set(env.ref("base.group_portal").ids)],
        }
    )
    project.write(
        {
            "privacy_visibility": "portal",
            "collaborator_ids": [Command.create({"partner_id": partner.id, "limited_access": True})],
        }
    )
    task.message_subscribe(partner_ids=partner.ids)
    with Form(task.with_user(volunteer), view="project.project_sharing_project_task_view_form") as form:
        form.name = "Mission reprise par le bénévole"
    assert task.name == "Mission reprise par le bénévole", "le bénévole n'a pas pu modifier sa mission"


@scenario("Subvention : un dossier passe à « gagné »")
def subvention():
    lead = env["crm.lead"].create({"name": "Subvention d'essai", "type": "opportunity", "expected_revenue": 1000})
    lead.action_set_won()
    assert lead.stage_id.is_won and lead.probability == 100, f"étape : {lead.stage_id.name}"


@scenario("Demande d'aide : un ticket est ouvert puis clos")
def ticket():
    item = env["helpdesk.ticket"].create({"name": "Demande d'essai", "description": "<p>Essai</p>"})
    closed = env["helpdesk.ticket.stage"].search([("closed", "=", True)], limit=1)
    assert closed, "aucune étape de clôture"
    item.stage_id = closed
    assert item.closed and item.closed_date, "ticket non clos"


@scenario("Document : une page garde ses versions")
def document():
    page = env["document.page"].create({"name": "Règlement d'essai", "content": "<p>Première version</p>"})
    page.write({"content": "<p>Deuxième version</p>"})
    assert len(page.history_ids) == 2, f"versions : {len(page.history_ids)}"


for label, function in SCENARIOS:
    try:
        reserve = function()
        env.flush_all()
        result = {"scenario": label, "reussi": True}
        if reserve:
            result["reserve"] = reserve
    except Exception as error:
        cause = f"{type(error).__name__}: {error}".strip().replace("\n", " ")[:300]
        where = traceback.extract_tb(error.__traceback__)[-1]
        result = {"scenario": label, "reussi": False, "erreur": f"{cause} ({where.name}, ligne {where.lineno})"}
    env.cr.rollback()
    env.invalidate_all()
    # Un groupe ajouté par un scénario resterait en mémoire après l'annulation.
    env.registry.clear_all_caches()
    print("SCENARIO " + json.dumps(result, ensure_ascii=False), flush=True)
