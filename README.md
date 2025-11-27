# Library Management - Odoo 18
> Résumé de "Odoo 18 Development Essentials" (Chapitres 3-6)

---

## 🎯 RÉSUMÉ EXÉCUTIF

| Chapitre | Quoi | Pourquoi | Comment |
|----------|------|----------|---------|
| **3** | Créer un module | Base de tout développement Odoo | `__manifest__.py` + `models/` |
| **4** | Définir les données | Structurer l'information | Champs + Relations + Contraintes |
| **5** | Réutiliser du code | Ne pas réinventer la roue | `_inherit`, `_inherits`, Mixins |
| **6** | Créer l'interface | Permettre l'interaction utilisateur | Vues XML + Sécurité + Web |

---

## 📐 ARCHITECTURE ODOO

```
┌─────────────────────────────────────────────────────────┐
│                      INTERFACE                          │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐   │
│  │  Form   │  │  List   │  │ Search  │  │   Web   │   │
│  │  View   │  │  View   │  │  View   │  │  QWeb   │   │
│  └────┬────┘  └────┬────┘  └────┬────┘  └────┬────┘   │
├───────┴────────────┴────────────┴────────────┴─────────┤
│                      SÉCURITÉ                           │
│         Groupes → Règles → Droits d'accès              │
├────────────────────────────────────────────────────────┤
│                      LOGIQUE                            │
│  ┌─────────────────────────────────────────────────┐   │
│  │                   MODÈLES                        │   │
│  │  ┌─────────┐  ┌───────────┐  ┌───────────────┐  │   │
│  │  │ Champs  │  │ Relations │  │  Contraintes  │  │   │
│  │  └─────────┘  └───────────┘  └───────────────┘  │   │
│  └─────────────────────────────────────────────────┘   │
├────────────────────────────────────────────────────────┤
│                    BASE DE DONNÉES                      │
│              PostgreSQL (Tables auto-générées)          │
└────────────────────────────────────────────────────────┘
```

---

## 📖 CHAPITRE 3 - Module

| Question | Réponse |
|----------|---------|
| **QUOI?** | Un module = une application Odoo |
| **POURQUOI?** | Organiser le code, réutilisable, installable |
| **COMMENT?** | Dossier avec `__manifest__.py` |

```python
# Structure minimale
module/
├── __init__.py          # Import des sous-modules
├── __manifest__.py      # Métadonnées (nom, version, dépendances)
└── models/
    ├── __init__.py
    └── mon_modele.py    # Définition des données
```

---

## 📖 CHAPITRE 4 - Modèles & Champs

| Question | Réponse |
|----------|---------|
| **QUOI?** | Modèle = table en BDD, Champ = colonne |
| **POURQUOI?** | Stocker et structurer les données |
| **COMMENT?** | Classe Python héritant de `models.Model` |

### Formule:
```
MODÈLE = _name + _description + CHAMPS + CONTRAINTES
```

### Types de champs:
```
Scalaires:  Char, Text, Html, Integer, Float, Boolean, Binary, Date, Datetime, Selection, Monetary
Relations:  Many2one (N→1), One2many (1→N), Many2many (N→N), Reference (polymorphique)
Calculés:   related, compute
```

### Relations visuelles:
```
Many2one:   LIVRE ───────► ÉDITEUR        (Un livre a UN éditeur)
One2many:   ÉDITEUR ◄───── LIVRES         (Un éditeur a PLUSIEURS livres)
Many2many:  LIVRES ◄─────► AUTEURS        (Plusieurs à plusieurs)
```

---

## 📖 CHAPITRE 5 - Héritage

| Question | Réponse |
|----------|---------|
| **QUOI?** | Étendre ou réutiliser des modèles existants |
| **POURQUOI?** | Éviter la duplication, personnaliser Odoo |
| **COMMENT?** | `_inherit`, `_inherits`, Mixins |

### 3 mécanismes:
```
┌──────────────────────────────────────────────────────────────┐
│ _inherit (Extension)                                         │
│ ────────────────────                                         │
│ AVANT: res.partner [name, email]                             │
│ APRÈS: res.partner [name, email, book_ids] ← Champ ajouté    │
│                                                              │
│ Usage: Ajouter champs/méthodes à un modèle existant          │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│ _inherits (Délégation)                                       │
│ ─────────────────────                                        │
│ library.member ──► res.partner                               │
│ [card_number]      [name, email, ...]                        │
│                                                              │
│ Member hérite TOUS les champs de Partner automatiquement     │
│ Usage: Créer un modèle basé sur un autre (composition)       │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│ Mixins (Fonctionnalités)                                     │
│ ────────────────────────                                     │
│ mail.thread      → Ajoute le chatter (messages, followers)   │
│ mail.activity    → Ajoute les activités planifiées           │
│                                                              │
│ Usage: Ajouter des comportements réutilisables               │
└──────────────────────────────────────────────────────────────┘
```

---

## 📖 CHAPITRE 6 - Interface

| Question | Réponse |
|----------|---------|
| **QUOI?** | Vues XML pour afficher les données |
| **POURQUOI?** | Permettre l'interaction utilisateur |
| **COMMENT?** | XML dans `views/`, référencé dans `__manifest__.py` |

### Structure des vues:
```
┌─────────────────────────────────────────┐
│ FORM (Édition)                          │
│ ┌─────────────────────────────────────┐ │
│ │ <header> Boutons d'action           │ │
│ ├─────────────────────────────────────┤ │
│ │ <sheet>                             │ │
│ │   <group> Champs organisés </group> │ │
│ │   <notebook> Onglets </notebook>    │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ LIST (Tableau)                          │
│ ┌─────────────────────────────────────┐ │
│ │ Nom    │ Date   │ Auteur │ Status  │ │
│ │ ────── │ ────── │ ────── │ ─────── │ │
│ │ Book 1 │ 2024   │ Author │ Active  │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ SEARCH (Filtres)                        │
│ [🔍 Recherche...] [Filtre ▼] [Groupe ▼]│
└─────────────────────────────────────────┘
```

### Sécurité en 3 couches:
```
1. GROUPES      → Qui peut accéder? (User, Manager)
2. RÈGLES       → Quels enregistrements? (domain_force)
3. ACCÈS        → Quelles opérations? (CRUD dans CSV)
```

### Web:
```
Controller (@http.route) → Template QWeb (t-foreach, t-field)
         ↓                           ↓
    /library/books         Rendu HTML dynamique
```

---

## 🔄 FLUX DE DÉVELOPPEMENT

```
1. __manifest__.py     → Déclarer le module
         ↓
2. models/*.py         → Définir les données
         ↓
3. security/*.xml/csv  → Configurer les accès
         ↓
4. views/*.xml         → Créer l'interface
         ↓
5. controllers/*.py    → Ajouter le web (optionnel)
         ↓
6. Installer/Upgrade   → Tester dans Odoo
```

---

## 📝 FORMULES CLÉS

```python
# MODÈLE
class Model(models.Model):
    _name = "module.model"           # Nom technique
    _description = "Description"      # Nom lisible
    _order = "field desc"            # Tri par défaut
    _inherit = "autre.model"         # Extension
    _inherits = {"model": "field"}   # Délégation

# CHAMP
field = fields.Type("Label", attributs...)

# VUE
<record model="ir.ui.view">
    <field name="model">module.model</field>
    <field name="arch" type="xml">
        <form/list/search>...</form/list/search>
    </field>
</record>

# MENU
<menuitem id="menu_id" action="action_id" parent="parent_id"/>

# SÉCURITÉ
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
```

---

## ✅ CHECKLIST DÉVELOPPEMENT

```
□ Module créé avec __manifest__.py
□ Modèles définis avec champs appropriés
□ Relations configurées (M2O, O2M, M2M)
□ Contraintes ajoutées (SQL + Python)
□ Sécurité: groupes + règles + accès
□ Vues: form + list + search
□ Menus et actions créés
□ Module installé et testé
```
