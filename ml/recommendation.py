"""
Intelligent Product Life-Cycle Analysis and Sustainable Recommendation System
Dynamic Circular Economy Recommendation Engine
"""
import json

CATEGORY_REPAIR_TIPS = {
    'Electronics': {
        'actions': [
            'Test motherboard capacitors and replace bloated/burned units.',
            'Reflow cold solder joints on primary input/output daughterboards.',
            'Clean internal contacts with 99% isopropyl alcohol.'
        ],
        'maintenance': 'Store in low-humidity environments; use certified surge suppressors; clean cooling vents quarterly.'
    },
    'Mobile Phones': {
        'actions': [
            'Install OEM-grade battery replacement to restore 100% peak capacity.',
            'Replace micro-cracked OLED/LCD glass and digitizer assembly.',
            'Clean lint and oxidization from USB-C/Lightning port and microphone mesh.'
        ],
        'maintenance': 'Maintain battery charge cycle between 20% and 80%; avoid direct sunlight and thermal throttling.'
    },
    'Laptops': {
        'actions': [
            'Replace thermal compound (paste) on CPU/GPU heat pipes.',
            'Upgrade mechanical hard drive to high-speed NVMe/SATA SSD and max RAM.',
            'Replace worn keyboard matrix or sticky trackpad buttons.'
        ],
        'maintenance': 'Perform bi-annual air duster blowouts; calibrate battery firmware; run fan speed health diagnostics.'
    },
    'Home Appliances': {
        'actions': [
            'Replace worn motor carbon brushes, drive belts, or rubber seals.',
            'Descale internal water heating elements and clear pump filters.',
            'Replace faulty bimetal thermostats or heating coils.'
        ],
        'maintenance': 'Regular filter cleaning; inspect power cables for crimping; run monthly self-clean/descaling cycles.'
    },
    'Furniture': {
        'actions': [
            'Re-dowel loose structural joints with polyurethane or PVA wood glue.',
            'Sand down surface imperfections, fill dents with wood grain filler, and refinish with non-toxic varnish.',
            'Re-tighten or replace hex fasteners and reinforce sagging seat webbing.'
        ],
        'maintenance': 'Keep away from damp walls and direct radiators; treat natural wood with beeswax polish semi-annually.'
    },
    'Clothing': {
        'actions': [
            'Invisible mending or decorative sashiko stitching on tears and wear spots.',
            'Replace faulty zip sliders, reinforce loose hem stitches, or re-attach reinforced buttons.',
            'Re-dye faded cotton or denim fabrics with eco-friendly cold water dyes.'
        ],
        'maintenance': 'Wash at 30°C on gentle cycle; air dry instead of tumble dry; use enzyme-free organic detergent.'
    },
    'Accessories': {
        'actions': [
            'Condition dried or cracked leather straps with natural mink or lanolin oil.',
            'Replace watch battery, caseback gasket, or re-pin clasp pins.',
            'Re-align hinges and ultrasonic clean spectacles and metal jewelry.'
        ],
        'maintenance': 'Store inside microfiber pouches; avoid perfume and solvent contact with hardware.'
    },
    'Other': {
        'actions': [
            'Disassemble housing, inspect mechanical wear points, and apply food-grade silicone lubricant.',
            'Reinforce stress fractures using two-part epoxy resin or plastic welding.',
            'Replace degraded fasteners with marine-grade stainless hardware.'
        ],
        'maintenance': 'Follow manufacturer cleaning routines; avoid overtightening fasteners.'
    }
}

CATEGORY_REUSE_IDEAS = {
    'Electronics': [
        'Repurpose audio components as dedicated workshop sound amplifiers.',
        'Convert legacy receivers or power supplies into bench testing equipment.',
        'Use electronic enclosures as DIY hobbyist microcontroller project cases.'
    ],
    'Mobile Phones': [
        'Transform into an IP surveillance camera using open-source RTSP apps.',
        'Use as an offline GPS navigation screen or dedicated car dashboard HUD.',
        'Repurpose as a smart digital desk clock, weather station, or Home Assistant dashboard.'
    ],
    'Laptops': [
        'Convert into a low-power 24/7 Linux home lab server, Plex media streamer, or NAS.',
        'Repurpose the display panel as a standalone HDMI secondary desktop monitor using an inexpensive driver board.',
        'Donate to educational nonprofits for student coding and web browsing practice.'
    ],
    'Home Appliances': [
        'Repurpose microwave transformers or appliance motors for workshop fabrication tooling.',
        'Use old microwave or toaster chassis as vintage storage boxes or industrial bookends.',
        'Convert washing machine drums into durable outdoor fire pits or decorative patio planters.'
    ],
    'Furniture': [
        'Upcycle old chest drawers into modular wall-mounted shelving or under-bed storage.',
        'Repurpose doors into rustic dining or workbench tabletops.',
        'Transform wooden chairs into outdoor garden flower stands.'
    ],
    'Clothing': [
        'Upcycle worn denim into heavy-duty tote bags, kitchen aprons, or tool rolls.',
        'Cut worn cotton garments into washable cleaning cloths and dusting rags.',
        'Quilt remnants into insulated picnic blankets or pet bed cushions.'
    ],
    'Accessories': [
        'Repurpose worn leather belts into drawer handles, book straps, or hanging shelf supports.',
        'Convert handbag chains into jewelry, key lanyards, or curtain tiebacks.',
        'Use vintage scarf fabrics as sustainable furoshiki gift wrap.'
    ],
    'Other': [
        'Repurpose modular sub-assemblies for creative arts and mechanical sculpture.',
        'Upcycle structural frames into storage racks or greenhouse supports.'
    ]
}

CATEGORY_RECYCLING_GUIDES = {
    'Electronics': {
        'guidelines': 'Electronic waste contains toxic heavy metals (lead, cadmium, mercury). Must never enter municipal landfills.',
        'method': 'Deliver to R2 or e-Stewards certified e-waste aggregation centers for mechanized sorting and circuit board pyrometallurgical smelting.',
        'materials': 'Copper coils, precious gold pins, silver solder, epoxy PCBs, ferrite cores.'
    },
    'Mobile Phones': {
        'guidelines': 'Li-ion battery puncture poses severe fire hazards. Tape battery terminals before drop-off.',
        'method': 'Drop off at certified telecom carrier recycling kiosks for hydrometallurgical cobalt and lithium recovery.',
        'materials': 'Lithium, cobalt, neodymium magnets, gold, tantalum, high-grade aluminum.'
    },
    'Laptops': {
        'guidelines': 'Securely wipe or mechanically destroy solid state drives prior to recycling to protect private data.',
        'method': 'Commercial electronics shredder facility with magnetic separation and optical sorting.',
        'materials': 'Aluminum alloy chassis, copper heat pipes, lithium polymer pouch cells, display indium tin oxide.'
    },
    'Home Appliances': {
        'guidelines': 'Cooling units require certified freon/refrigerant gas vacuum recovery before scrap shredding.',
        'method': 'Scrap metal recycling yards with industrial hammer mills and Eddy-current separators.',
        'materials': 'Ferrous steel, copper winding wires, aluminum radiator coils, high-impact polystyrene.'
    },
    'Furniture': {
        'guidelines': 'Separate treated composite woods (MDF, particle board) from solid timber and metal hardware.',
        'method': 'Municipal bulky waste wood chipper facilities for biomass fuel pellets or particleboard binder processing.',
        'materials': 'Natural timber, steel brackets, polyurethane foam, polyester upholstery.'
    },
    'Clothing': {
        'guidelines': 'Ensure garments are clean and dry to prevent mold contamination in textile sorting bins.',
        'method': 'Mechanical fiber shredding into shoddy yarn for acoustic insulation and automotive sound dampening.',
        'materials': 'Cotton cellulose fibers, polyester filaments, wool, blended polymers.'
    },
    'Accessories': {
        'guidelines': 'Remove synthetic adhesives and composite glass elements from metal components.',
        'method': 'Precious metal refining or scrap metal melt-down and casting.',
        'materials': 'Stainless steel, brass, sterling silver, synthetic polymers.'
    },
    'Other': {
        'guidelines': 'Disassemble into mono-material fractions (plastics, metals, organics) according to resin codes.',
        'method': 'Municipal hazardous waste or specialty circular processing depot.',
        'materials': 'Recyclable polymers (#1 PET, #2 HDPE, #5 PP), structural alloys.'
    }
}


def calculate_sustainability_metrics(product_data, predicted_class):
    """
    Computes rigorous sustainability and circular economy indexes (0-100)
    based on product age, physical condition, damage level, functional status,
    repairability, and the SVM-predicted classification.
    """
    condition = product_data.get('condition', 'Average')
    damage = product_data.get('damage_level', 'Minor')
    functional = product_data.get('functional_status', 'Fully Functional')
    repairability = product_data.get('repairability', 'Medium')
    age = float(product_data.get('age', 1.0))
    category = product_data.get('category', 'Other')
    orig_price = float(product_data.get('original_price', 100.0))
    market_val = float(product_data.get('market_value', 50.0))
    
    # 1. Condition Score (0-100)
    cond_weights = {'Damaged': 15, 'Poor': 35, 'Average': 60, 'Good': 85, 'Excellent': 100}
    damage_penalties = {'None': 0, 'Minor': 10, 'Moderate': 25, 'Severe': 50}
    func_weights = {'Not Functional': 10, 'Partially Functional': 50, 'Fully Functional': 100}
    
    raw_condition = (cond_weights.get(condition, 50) * 0.5) + (func_weights.get(functional, 50) * 0.5)
    condition_score = max(5.0, min(100.0, raw_condition - damage_penalties.get(damage, 10)))
    
    # 2. Repairability Score (0-100)
    repair_weights = {'Not Repairable': 10, 'Low': 35, 'Medium': 70, 'High': 95}
    base_repair = repair_weights.get(repairability, 50)
    # Penalize if severely damaged or non-functional
    if damage == 'Severe':
        base_repair = max(10, base_repair - 30)
    repairability_score = round(max(5.0, min(100.0, base_repair)), 1)
    
    # 3. Reusability Score (0-100)
    age_factor = max(0.2, 1.0 - (age * 0.08))  # Gradual decay with age
    reusability_score = round(max(10.0, min(100.0, (condition_score * 0.7 + func_weights.get(functional, 50) * 0.3) * age_factor)), 1)
    
    # 4. Waste Reduction Potential (%)
    class_waste_diverted = {
        'Resalable': 95.0,
        'Reusable': 90.0,
        'Repairable': 82.0,
        'Recyclable': 55.0
    }
    waste_reduction_pct = round(class_waste_diverted.get(predicted_class, 70.0) * (0.85 + (condition_score / 100.0) * 0.15), 1)
    waste_reduction_pct = min(99.0, max(30.0, waste_reduction_pct))
    
    # 5. Estimated Life Extension (Years)
    base_extensions = {
        'Resalable': max(1.5, round(3.5 - (age * 0.2), 1)),
        'Reusable': max(1.0, round(3.0 - (age * 0.15), 1)),
        'Repairable': max(0.8, round(2.5 * (repairability_score / 100.0), 1)),
        'Recyclable': 0.0
    }
    life_extension_years = base_extensions.get(predicted_class, 1.0)
    
    # 6. CO2 Offset Estimate (kg CO2e)
    # Based on embedded carbon avoidance by keeping product in service vs new production
    category_carbon_baseline = {
        'Electronics': 45.0,
        'Mobile Phones': 60.0,
        'Laptops': 180.0,
        'Home Appliances': 120.0,
        'Furniture': 85.0,
        'Clothing': 25.0,
        'Accessories': 15.0,
        'Other': 35.0
    }
    baseline_co2 = category_carbon_baseline.get(category, 40.0)
    co2_offset_kg = round(baseline_co2 * (waste_reduction_pct / 100.0), 1)
    
    # 7. Comprehensive Sustainability Score (0-100)
    # Composite balance of condition, repairability, reusability and waste reduction
    composite = (
        (condition_score * 0.25) +
        (repairability_score * 0.25) +
        (reusability_score * 0.25) +
        (waste_reduction_pct * 0.25)
    )
    
    # Adjust slightly based on primary circular strategy
    if predicted_class == 'Resalable':
        composite = min(100.0, composite * 1.08)
    elif predicted_class == 'Reusable':
        composite = min(100.0, composite * 1.04)
    elif predicted_class == 'Recyclable':
        composite = composite * 0.85
        
    sustainability_score = round(max(10.0, min(100.0, composite)), 1)
    
    return {
        'condition_score': round(condition_score, 1),
        'repairability_score': round(repairability_score, 1),
        'reusability_score': round(reusability_score, 1),
        'waste_reduction_pct': round(waste_reduction_pct, 1),
        'life_extension_years': round(life_extension_years, 1),
        'co2_offset_kg': round(co2_offset_kg, 1),
        'sustainability_score': round(sustainability_score, 1)
    }


def generate_recommendations(product_data, predicted_class, sustainability_metrics):
    """
    Generates tailored, highly granular recommendations across all four circular
    economy avenues (Repair, Reuse, Resale, Recycling) with special emphasis on
    the SVM-classified primary life-cycle path.
    """
    category = product_data.get('category', 'Other')
    orig_price = float(product_data.get('original_price', 100.0))
    market_val = float(product_data.get('market_value', 50.0))
    age = float(product_data.get('age', 1.0))
    condition = product_data.get('condition', 'Average')
    damage = product_data.get('damage_level', 'Minor')
    functional = product_data.get('functional_status', 'Fully Functional')
    repairability = product_data.get('repairability', 'Medium')
    
    # Cost & Resale Financial Projections
    damage_repair_mult = {'None': 0.05, 'Minor': 0.15, 'Moderate': 0.35, 'Severe': 0.65}
    est_repair_cost = round(orig_price * damage_repair_mult.get(damage, 0.20), 2)
    # Cap repair cost at market value + 20%
    est_repair_cost = min(est_repair_cost, round(max(orig_price * 0.5, market_val * 1.2), 2))
    
    # Dynamic Estimated Resale Valuation
    condition_resale_mult = {'Damaged': 0.2, 'Poor': 0.4, 'Average': 0.7, 'Good': 0.85, 'Excellent': 1.0}
    adjusted_resale_low = round(market_val * condition_resale_mult.get(condition, 0.6) * 0.85, 2)
    adjusted_resale_high = round(market_val * condition_resale_mult.get(condition, 0.6) * 1.15, 2)
    
    # Category Lookups
    cat_repair = CATEGORY_REPAIR_TIPS.get(category, CATEGORY_REPAIR_TIPS['Other'])
    cat_reuse = CATEGORY_REUSE_IDEAS.get(category, CATEGORY_REUSE_IDEAS['Other'])
    cat_recycle = CATEGORY_RECYCLING_GUIDES.get(category, CATEGORY_RECYCLING_GUIDES['Other'])
    
    # Detailed recommendations per pillar
    repair_details = {
        'title': 'Restoration & Repair Protocol',
        'is_primary': (predicted_class == 'Repairable'),
        'actions': cat_repair['actions'],
        'maintenance_suggestion': cat_repair['maintenance'],
        'estimated_repair_cost': f"${est_repair_cost:,.2f}",
        'repair_viability': (
            'Highly Recommended (Cost is < 35% of replacement value)'
            if est_repair_cost < (orig_price * 0.35)
            else 'Conditional (Inspect internal components before committing funds)'
        ),
        'life_extension_impact': (
            f"Successfully resolving identified issues extends product service life by approximately "
            f"{sustainability_metrics['life_extension_years']} years, preventing {sustainability_metrics['co2_offset_kg']} kg CO2e."
        )
    }
    
    reuse_details = {
        'title': 'Creative Reuse & Repurposing',
        'is_primary': (predicted_class == 'Reusable'),
        'alternative_applications': cat_reuse,
        'practical_suggestions': (
            f"Given the {condition.lower()} condition and {age:.1f} years of usage, this {category.lower()} "
            f"remains mechanically viable for secondary and non-critical workflows."
        ),
        'environmental_gain': 'Zero-cost diversion from landfill without requiring new manufacturing emissions.'
    }
    
    resale_details = {
        'title': 'Secondary Market Resale Strategy',
        'is_primary': (predicted_class == 'Resalable'),
        'estimated_resale_range': f"${adjusted_resale_low:,.2f} - ${adjusted_resale_high:,.2f}",
        'preparation_tips': [
            'Clean exterior thoroughly using category-safe micro-fiber cloths and solvents.',
            'Restore factory settings, wipe credentials, and log out of all linked accounts.',
            'Photograph under bright daylight showing all sides, accessories, and honest flaws.',
            'Include original packaging, user manuals, and power adapters if still available.'
        ],
        'recommended_platforms': [
            'Online marketplaces (eBay, Facebook Marketplace, Mercari, Swappa)',
            'Specialized trade-in refurbishers (BackMarket, Gazelle, KeH)',
            'Local classifieds and community buy/sell groups'
        ]
    }
    
    recycle_details = {
        'title': 'Responsible End-of-Life Recycling',
        'is_primary': (predicted_class == 'Recyclable'),
        'disposal_instructions': cat_recycle['guidelines'],
        'recommended_method': cat_recycle['method'],
        'recoverable_materials': cat_recycle['materials'],
        'e_waste_significance': (
            'Electronics and consumer goods contain valuable rare-earth metals and hazardous chemicals. '
            'Certified closed-loop recycling recaptures critical minerals while preventing toxic leachate into groundwater.'
        )
    }
    
    return {
        'primary_recommendation': predicted_class,
        'repair': repair_details,
        'reuse': reuse_details,
        'resale': resale_details,
        'recycling': recycle_details,
        'summary': (
            f"Based on the SVM classification, this {category} is best suited for '{predicted_class.upper()}'. "
            f"Following the circular guidance below will yield an estimated Sustainability Score of "
            f"{sustainability_metrics['sustainability_score']}/100 and a Waste Reduction Potential of "
            f"{sustainability_metrics['waste_reduction_pct']}%."
        )
    }
