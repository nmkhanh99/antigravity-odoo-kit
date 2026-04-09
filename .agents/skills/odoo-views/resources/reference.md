# Views Skill - Odoo 19

## 1. View Types Overview

Odoo có nhiều loại views cho các mục đích khác nhau:

| View Type | Purpose | Common Use |
|-----------|---------|------------|
| **Form** | Detail view | Create/Edit single record |
| **List** | Table view | List of records |
| **Kanban** | Card view | Visual workflow |
| **Search** | Filters & search | Search bar configuration |
| **Calendar** | Calendar view | Events, meetings |
| **Gantt** | Timeline view | Project planning |
| **Graph** | Charts | Analytics, reporting |
| **Pivot** | Pivot table | Data analysis |
| **Activity** | Activities | Task management |

---

## 2. Form Views

### 2.1 Basic Form Structure

```xml
<odoo>
    <record id="view_my_model_form" model="ir.ui.view">
        <field name="name">my.model.form</field>
        <field name="model">my.model</field>
        <field name="arch" type="xml">
            <form string="My Model">
                <header>
                    <!-- Status bar & action buttons -->
                    <button name="action_confirm" string="Confirm" 
                            type="object" class="btn-primary"
                            states="draft"/>
                    <field name="state" widget="statusbar" 
                           statusbar_visible="draft,confirmed,done"/>
                </header>
                <sheet>
                    <!-- Form content -->
                    <div class="oe_title">
                        <h1>
                            <field name="name" placeholder="Name..."/>
                        </h1>
                    </div>
                    <group>
                        <group>
                            <field name="partner_id"/>
                            <field name="date"/>
                        </group>
                        <group>
                            <field name="amount"/>
                            <field name="currency_id"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Lines">
                            <field name="line_ids">
                                <list editable="bottom">
                                    <field name="product_id"/>
                                    <field name="quantity"/>
                                    <field name="price_unit"/>
                                    <field name="price_subtotal"/>
                                </list>
                            </field>
                        </page>
                        <page string="Other Info">
                            <group>
                                <field name="notes"/>
                            </group>
                        </page>
                    </notebook>
                </sheet>
                <!-- Odoo 19: <chatter/> shorthand -->
                <chatter/>
                <!-- Legacy (still works):
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="message_ids"/>
                </div>
                -->
            </form>
        </field>
    </record>
</odoo>
```

### 2.2 Form Elements

#### Header Section
```xml
<header>
    <!-- Action buttons -->
    <button name="action_confirm" string="Confirm" 
            type="object" class="btn-primary"
            states="draft" groups="base.group_user"/>
    
    <button name="action_cancel" string="Cancel" 
            type="object" class="btn-secondary"
            confirm="Are you sure?"/>
    
    <!-- Status bar -->
    <field name="state" widget="statusbar" 
           statusbar_visible="draft,confirmed,done"
           options="{'clickable': '1'}"/>
</header>
```

#### Sheet Section
```xml
<sheet>
    <!-- Title -->
    <div class="oe_title">
        <h1><field name="name"/></h1>
        <h3><field name="subtitle"/></h3>
    </div>
    
    <!-- Smart buttons -->
    <div class="oe_button_box" name="button_box">
        <button name="action_view_invoices" type="object" 
                class="oe_stat_button" icon="fa-pencil-square-o">
            <field name="invoice_count" widget="statinfo" 
                   string="Invoices"/>
        </button>
    </div>
    
    <!-- Fields in groups -->
    <group>
        <group string="General Info">
            <field name="partner_id"/>
            <field name="date"/>
        </group>
        <group string="Financial">
            <field name="amount"/>
        </group>
    </group>
</sheet>
```

#### Notebook (Tabs)
```xml
<notebook>
    <page string="Tab 1" name="tab1">
        <field name="line_ids"/>
    </page>
    <!-- Odoo 19: direct modifier (NOT attrs dict) -->
    <page string="Tab 2" name="tab2" invisible="state == 'draft'">
        <group>
            <field name="notes"/>
        </group>
    </page>
</notebook>
```

### 2.3 Field Attributes

```xml
<!-- Required field -->
<field name="partner_id" required="1"/>

<!-- Readonly field -->
<field name="total_amount" readonly="1"/>

<!-- Invisible field -->
<field name="internal_code" invisible="1"/>

<!-- Domain filter -->
<field name="partner_id" domain="[('is_company', '=', True)]"/>

<!-- Context -->
<field name="partner_id" context="{'default_is_company': True}"/>

<!-- Options -->
<field name="date" options="{'datepicker': {'daysOfWeekDisabled': [0, 6]}}"/>

<!-- Placeholder -->
<field name="name" placeholder="Enter name..."/>

<!-- Help text -->
<field name="code" help="Unique code for this record"/>
```

### 2.4 Dynamic Modifiers (Odoo 19)

```xml
<!-- Odoo 19: Use DIRECT modifiers (NOT attrs dict) -->

<!-- Conditional visibility -->
<field name="invoice_id" invisible="state != 'invoiced'"/>

<!-- Conditional required -->
<field name="reason" required="state == 'cancelled'"/>

<!-- Conditional readonly -->
<field name="amount" readonly="state in ('done', 'cancel')"/>

<!-- Multiple conditions (AND) -->
<field name="field1" invisible="state == 'draft' and type == 'service'"/>

<!-- Multiple conditions (OR) -->
<field name="field2" invisible="state == 'draft' or type == 'service'"/>

<!-- Available Python expression variables -->
<!-- today: current date (date object)
     now: current datetime
     uid: current user ID
     context: request context dict
     parent: parent record (in One2many sub-views) -->
<field name="deadline" readonly="date < today"/>

<!-- ⚠️ DEPRECATED: attrs dict syntax (do NOT use in Odoo 19) -->
<!-- <field name="invoice_id" attrs="{'invisible': [('state', '!=', 'invoiced')]}"/> -->
```

---

## 3. List Views

### 3.1 Basic List View

```xml
<record id="view_my_model_tree" model="ir.ui.view">
    <field name="name">my.model.tree</field>
    <field name="model">my.model</field>
    <field name="arch" type="xml">
        <list string="My Models" 
              decoration-muted="state == 'cancelled'"
              decoration-success="state == 'done'"
              decoration-danger="state == 'error'">
            
            <field name="name"/>
            <field name="partner_id"/>
            <field name="date"/>
            <field name="amount_total" sum="Total"/>
            <field name="state"/>
        </list>
    </field>
</record>
```

### 3.2 Editable Tree

```xml
<list string="Order Lines" editable="bottom">
    <field name="sequence" widget="handle"/>
    <field name="product_id"/>
    <field name="description"/>
    <field name="quantity"/>
    <field name="price_unit"/>
    <field name="discount"/>
    <field name="price_subtotal" readonly="1"/>
</list>
```

### 3.3 Tree Decorations

```xml
<list decoration-bf="state=='confirmed'"
      decoration-it="state=='draft'"
      decoration-danger="state=='cancelled'"
      decoration-info="state=='pending'"
      decoration-muted="active==False"
      decoration-success="state=='done'">
    <field name="name"/>
    <field name="state"/>
    <field name="active" invisible="1"/>
</list>
```

### 3.4 Tree with Actions

```xml
<list>
    <field name="name"/>
    <field name="date"/>
    <button name="action_confirm" string="Confirm" 
            type="object" icon="fa-check"
            invisible="state != 'draft'"/>
    <button name="action_cancel" string="Cancel" 
            type="object" icon="fa-times"
            confirm="Are you sure?"/>
</list>
```

---

## 4. Kanban Views

### 4.1 Basic Kanban

```xml
<record id="view_my_model_kanban" model="ir.ui.view">
    <field name="name">my.model.kanban</field>
    <field name="model">my.model</field>
    <field name="arch" type="xml">
        <kanban default_group_by="state" class="o_kanban_small_column">
            <field name="id"/>
            <field name="name"/>
            <field name="partner_id"/>
            <field name="state"/>
            <field name="color"/>
            
            <templates>
                <t t-name="kanban-box">
                    <div t-attf-class="oe_kanban_color_#{kanban_getcolor(record.color.raw_value)} oe_kanban_card oe_kanban_global_click">
                        <div class="o_dropdown_kanban dropdown">
                            <a class="dropdown-toggle o-no-caret btn" role="button" data-toggle="dropdown" href="#" aria-label="Dropdown menu" title="Dropdown menu">
                                <span class="fa fa-ellipsis-v"/>
                            </a>
                            <div class="dropdown-menu" role="menu">
                                <a role="menuitem" type="edit" class="dropdown-item">Edit</a>
                                <a role="menuitem" type="delete" class="dropdown-item">Delete</a>
                            </div>
                        </div>
                        
                        <div class="oe_kanban_content">
                            <div class="o_kanban_record_top">
                                <div class="o_kanban_record_headings">
                                    <strong class="o_kanban_record_title">
                                        <field name="name"/>
                                    </strong>
                                </div>
                            </div>
                            <div class="o_kanban_record_body">
                                <field name="partner_id"/>
                            </div>
                            <div class="o_kanban_record_bottom">
                                <div class="oe_kanban_bottom_left">
                                    <field name="priority" widget="priority"/>
                                </div>
                                <div class="oe_kanban_bottom_right">
                                    <img t-att-src="kanban_image('res.users', 'avatar_128', record.user_id.raw_value)" 
                                         t-att-title="record.user_id.value" 
                                         t-att-alt="record.user_id.value" 
                                         width="24" height="24" class="oe_kanban_avatar"/>
                                </div>
                            </div>
                        </div>
                    </div>
                </t>
            </templates>
        </kanban>
    </field>
</record>
```

---

## 5. Search Views

### 5.1 Comprehensive Search View

```xml
<record id="view_my_model_search" model="ir.ui.view">
    <field name="name">my.model.search</field>
    <field name="model">my.model</field>
    <field name="arch" type="xml">
        <search string="Search My Model">
            <!-- Search fields -->
            <field name="name" string="Name" filter_domain="['|', ('name', 'ilike', self), ('code', 'ilike', self)]"/>
            <field name="partner_id"/>
            <field name="state"/>
            
            <!-- Filters -->
            <filter string="Draft" name="draft" domain="[('state', '=', 'draft')]"/>
            <filter string="Confirmed" name="confirmed" domain="[('state', '=', 'confirmed')]"/>
            <separator/>
            <filter string="Active" name="active" domain="[('active', '=', True)]"/>
            <filter string="Archived" name="inactive" domain="[('active', '=', False)]"/>
            
            <!-- Date filters -->
            <separator/>
            <filter string="Today" name="today" 
                    domain="[('date', '=', context_today().strftime('%Y-%m-%d'))]"/>
            <filter string="This Month" name="this_month" 
                    domain="[('date', '&gt;=', context_today().strftime('%Y-%m-01'))]"/>
            
            <!-- Group by -->
            <group expand="0" string="Group By">
                <filter string="Partner" name="group_partner" context="{'group_by': 'partner_id'}"/>
                <filter string="State" name="group_state" context="{'group_by': 'state'}"/>
                <filter string="Date" name="group_date" context="{'group_by': 'date'}"/>
            </group>
        </search>
    </field>
</record>
```

---

## 6. Other View Types

### 6.1 Calendar View

```xml
<record id="view_my_model_calendar" model="ir.ui.view">
    <field name="name">my.model.calendar</field>
    <field name="model">my.model</field>
    <field name="arch" type="xml">
        <calendar string="Calendar" 
                  date_start="start_date" 
                  date_stop="end_date"
                  color="partner_id"
                  mode="month">
            <field name="name"/>
            <field name="partner_id"/>
        </calendar>
    </field>
</record>
```

### 6.2 Graph View

```xml
<record id="view_my_model_graph" model="ir.ui.view">
    <field name="name">my.model.graph</field>
    <field name="model">my.model</field>
    <field name="arch" type="xml">
        <graph string="Analysis" type="bar" stacked="True">
            <field name="partner_id"/>
            <field name="amount" type="measure"/>
        </graph>
    </field>
</record>
```

### 6.3 Pivot View

```xml
<record id="view_my_model_pivot" model="ir.ui.view">
    <field name="name">my.model.pivot</field>
    <field name="model">my.model</field>
    <field name="arch" type="xml">
        <pivot string="Pivot Analysis">
            <field name="partner_id" type="row"/>
            <field name="state" type="col"/>
            <field name="amount" type="measure"/>
        </pivot>
    </field>
</record>
```

---

## 7. View Inheritance

### 7.1 Extend Existing View

```xml
<record id="view_partner_form_inherit" model="ir.ui.view">
    <field name="name">res.partner.form.inherit</field>
    <field name="model">res.partner</field>
    <field name="inherit_id" ref="base.view_partner_form"/>
    <field name="arch" type="xml">
        <!-- Add field after 'email' -->
        <field name="email" position="after">
            <field name="tax_id"/>
        </field>
        
        <!-- Add field inside group -->
        <xpath expr="//group[@name='sale']" position="inside">
            <field name="custom_field"/>
        </xpath>
        
        <!-- Replace field -->
        <field name="phone" position="replace">
            <field name="phone" placeholder="Phone Number"/>
        </field>
        
        <!-- Add attribute -->
        <field name="website" position="attributes">
            <attribute name="required">1</attribute>
        </field>
    </field>
</record>
```

### 7.2 XPath Positions

```xml
<!-- after: Add after element -->
<xpath expr="//field[@name='name']" position="after">
    <field name="new_field"/>
</xpath>

<!-- before: Add before element -->
<xpath expr="//field[@name='name']" position="before">
    <field name="new_field"/>
</xpath>

<!-- inside: Add inside element -->
<xpath expr="//group[@name='group1']" position="inside">
    <field name="new_field"/>
</xpath>

<!-- replace: Replace element -->
<xpath expr="//field[@name='name']" position="replace">
    <field name="name" string="New Label"/>
</xpath>

<!-- attributes: Modify attributes -->
<xpath expr="//field[@name='name']" position="attributes">
    <attribute name="required">1</attribute>
    <attribute name="readonly">1</attribute>
</xpath>
```

---

## 8. Widgets

### 8.1 Common Widgets

```xml
<!-- Many2one with create/edit -->
<field name="partner_id" widget="many2one" options="{'no_create': True, 'no_open': True}"/>

<!-- Many2many tags -->
<field name="tag_ids" widget="many2many_tags" options="{'color_field': 'color'}"/>

<!-- Selection with badges -->
<field name="priority" widget="priority"/>
<field name="state" widget="badge"/>

<!-- Boolean as toggle -->
<field name="active" widget="boolean_toggle"/>

<!-- Monetary -->
<field name="amount" widget="monetary" options="{'currency_field': 'currency_id'}"/>

<!-- Percentage -->
<field name="discount" widget="percentage"/>

<!-- Image -->
<field name="image" widget="image" options="{'size': [90, 90]}"/>

<!-- HTML editor -->
<field name="description" widget="html"/>

<!-- Phone -->
<field name="phone" widget="phone"/>

<!-- Email -->
<field name="email" widget="email"/>

<!-- URL -->
<field name="website" widget="url"/>

<!-- Progress bar -->
<field name="progress" widget="progressbar"/>

<!-- Handle (for sorting) -->
<field name="sequence" widget="handle"/>
```

---

## 9. Actions & Menus

### 9.1 Window Action

```xml
<record id="action_my_model" model="ir.actions.act_window">
    <field name="name">My Models</field>
    <field name="res_model">my.model</field>
    <field name="view_mode">list,form,kanban,calendar,graph,pivot</field>
    <field name="context">{}</field>
    <field name="help" type="html">
        <p class="o_view_nocontent_smiling_face">
            Create your first record!
        </p>
</record>
```

### 9.2 Menu

```xml
<!-- Root menu -->
<menuitem id="menu_my_module_root" 
          name="My Module" 
          sequence="10"/>

<!-- Submenu -->
<menuitem id="menu_my_model" 
          name="My Models" 
          parent="menu_my_module_root" 
          action="action_my_model" 
          sequence="10"/>
```

---

## 10. Best Practices

### DO ✅
- Use meaningful XML IDs
- Group related fields
- Use notebooks for complex forms
- Implement search views with filters
- Use appropriate widgets
- Add help text for complex fields
- Use view inheritance instead of duplicating

### DON'T ❌
- Don't use `attrs` dict (use direct modifiers `readonly=`, `invisible=`, `required=`)
- Don't forget search views
- Don't hardcode colors/styles
- Don't create views without proper structure
- Don't ignore mobile responsiveness
- Don't use `<tree>` tag (use `<list>` in Odoo 19)

---

**Status**: ✅ Complete  
**Last Updated**: 23/02/2026
