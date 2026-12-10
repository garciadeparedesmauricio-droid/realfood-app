// Generado con `npm run db:types` (Supabase CLI). No editar a mano.

export type Json =
  | string
  | number
  | boolean
  | null
  | { [key: string]: Json | undefined }
  | Json[]

export type Database = {
  __InternalSupabase: {
    PostgrestVersion: "17.1"
  }
  public: {
    Tables: {
      allergens: {
        Row: { code: string; name_es: string; sort_order: number }
        Insert: { code: string; name_es: string; sort_order?: number }
        Update: { code?: string; name_es?: string; sort_order?: number }
        Relationships: []
      }
      diets: {
        Row: { code: string; description_es: string | null; name_es: string; sort_order: number }
        Insert: { code: string; description_es?: string | null; name_es: string; sort_order?: number }
        Update: { code?: string; description_es?: string | null; name_es?: string; sort_order?: number }
        Relationships: []
      }
      kitchen_equipment: {
        Row: { code: string; icon: string | null; name_es: string; sort_order: number }
        Insert: { code: string; icon?: string | null; name_es: string; sort_order?: number }
        Update: { code?: string; icon?: string | null; name_es?: string; sort_order?: number }
        Relationships: []
      }
      favorite_recipes: {
        Row: { created_at: string; profile_id: string; recipe_id: string }
        Insert: { created_at?: string; profile_id: string; recipe_id: string }
        Update: { created_at?: string; profile_id?: string; recipe_id?: string }
        Relationships: [
          { foreignKeyName: "favorite_recipes_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
          { foreignKeyName: "favorite_recipes_recipe_id_fkey"; columns: ["recipe_id"]; isOneToOne: false; referencedRelation: "recipes"; referencedColumns: ["id"] },
        ]
      }
      ingredient_allergens: {
        Row: { allergen_code: string; ingredient_id: string }
        Insert: { allergen_code: string; ingredient_id: string }
        Update: { allergen_code?: string; ingredient_id?: string }
        Relationships: [
          { foreignKeyName: "ingredient_allergens_allergen_code_fkey"; columns: ["allergen_code"]; isOneToOne: false; referencedRelation: "allergens"; referencedColumns: ["code"] },
          { foreignKeyName: "ingredient_allergens_ingredient_id_fkey"; columns: ["ingredient_id"]; isOneToOne: false; referencedRelation: "ingredients"; referencedColumns: ["id"] },
        ]
      }
      ingredients: {
        Row: {
          aisle: Database["public"]["Enums"]["supermarket_aisle"]
          carbs_100g: number
          created_at: string
          created_by: string | null
          default_unit: Database["public"]["Enums"]["measure_unit"]
          density_g_ml: number
          fat_100g: number
          fiber_100g: number
          id: string
          is_mediterranean_limited: boolean
          is_paleo_excluded: boolean
          is_vegan: boolean
          is_vegetarian: boolean
          kcal_100g: number
          name_es: string
          notes_es: string | null
          price_per_kg: number | null
          processing_level: Database["public"]["Enums"]["processing_level"]
          protein_100g: number
          salt_100g: number
          sat_fat_100g: number
          slug: string
          source: string | null
          sugar_100g: number
          unit_weight_g: number | null
          updated_at: string
        }
        Insert: {
          aisle?: Database["public"]["Enums"]["supermarket_aisle"]
          carbs_100g?: number
          created_at?: string
          created_by?: string | null
          default_unit?: Database["public"]["Enums"]["measure_unit"]
          density_g_ml?: number
          fat_100g?: number
          fiber_100g?: number
          id?: string
          is_mediterranean_limited?: boolean
          is_paleo_excluded?: boolean
          is_vegan?: boolean
          is_vegetarian?: boolean
          kcal_100g?: number
          name_es: string
          notes_es?: string | null
          price_per_kg?: number | null
          processing_level?: Database["public"]["Enums"]["processing_level"]
          protein_100g?: number
          salt_100g?: number
          sat_fat_100g?: number
          slug?: string
          source?: string | null
          sugar_100g?: number
          unit_weight_g?: number | null
          updated_at?: string
        }
        Update: Partial<Database["public"]["Tables"]["ingredients"]["Insert"]>
        Relationships: [
          { foreignKeyName: "ingredients_created_by_fkey"; columns: ["created_by"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      shopping_lists: {
        Row: { created_at: string; id: string; profile_id: string; updated_at: string; week_start: string }
        Insert: { created_at?: string; id?: string; profile_id?: string; updated_at?: string; week_start: string }
        Update: { created_at?: string; id?: string; profile_id?: string; updated_at?: string; week_start?: string }
        Relationships: [
          { foreignKeyName: "shopping_lists_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      shopping_list_items: {
        Row: {
          aisle: Database["public"]["Enums"]["supermarket_aisle"]
          created_at: string
          display_quantity: number | null
          display_unit: Database["public"]["Enums"]["measure_unit"] | null
          grams: number | null
          id: string
          ingredient_id: string | null
          is_checked: boolean
          is_manual: boolean
          list_id: string
          name_es: string
          note_es: string | null
        }
        Insert: {
          aisle?: Database["public"]["Enums"]["supermarket_aisle"]
          created_at?: string
          display_quantity?: number | null
          display_unit?: Database["public"]["Enums"]["measure_unit"] | null
          grams?: number | null
          id?: string
          ingredient_id?: string | null
          is_checked?: boolean
          is_manual?: boolean
          list_id: string
          name_es: string
          note_es?: string | null
        }
        Update: {
          aisle?: Database["public"]["Enums"]["supermarket_aisle"]
          created_at?: string
          display_quantity?: number | null
          display_unit?: Database["public"]["Enums"]["measure_unit"] | null
          grams?: number | null
          id?: string
          ingredient_id?: string | null
          is_checked?: boolean
          is_manual?: boolean
          list_id?: string
          name_es?: string
          note_es?: string | null
        }
        Relationships: [
          { foreignKeyName: "shopping_list_items_list_id_fkey"; columns: ["list_id"]; isOneToOne: false; referencedRelation: "shopping_lists"; referencedColumns: ["id"] },
          { foreignKeyName: "shopping_list_items_ingredient_id_fkey"; columns: ["ingredient_id"]; isOneToOne: false; referencedRelation: "ingredients"; referencedColumns: ["id"] },
        ]
      }
      body_measurements: {
        Row: { created_at: string; id: string; measured_on: string; profile_id: string; waist_cm: number | null; weight_kg: number | null }
        Insert: { created_at?: string; id?: string; measured_on?: string; profile_id?: string; waist_cm?: number | null; weight_kg?: number | null }
        Update: { created_at?: string; id?: string; measured_on?: string; profile_id?: string; waist_cm?: number | null; weight_kg?: number | null }
        Relationships: [
          { foreignKeyName: "body_measurements_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      water_logs: {
        Row: { log_date: string; ml: number; profile_id: string; updated_at: string }
        Insert: { log_date?: string; ml?: number; profile_id?: string; updated_at?: string }
        Update: { log_date?: string; ml?: number; profile_id?: string; updated_at?: string }
        Relationships: [
          { foreignKeyName: "water_logs_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      food_photo_analyses: {
        Row: {
          completed_at: string | null
          created_at: string
          description: string | null
          error_message: string | null
          id: string
          input_tokens: number | null
          model: string | null
          output_tokens: number | null
          photo_path: string | null
          profile_id: string
          result: Json | null
          status: string
        }
        Insert: { id?: string; photo_path?: string | null; description?: string | null }
        Update: {
          status?: string
          result?: Json | null
          error_message?: string | null
          model?: string | null
          input_tokens?: number | null
          output_tokens?: number | null
          completed_at?: string | null
        }
        Relationships: [
          { foreignKeyName: "food_photo_analyses_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      food_log_entries: {
        Row: {
          analysis_id: string | null
          carbs_g: number
          created_at: string
          description: string | null
          fat_g: number
          fiber_g: number | null
          id: string
          is_edited: boolean
          kcal: number
          log_date: string
          meal: Database["public"]["Enums"]["food_log_meal"]
          photo_path: string | null
          processing_level: Database["public"]["Enums"]["processing_level"] | null
          profile_id: string
          protein_g: number
          source: string
          title: string
          updated_at: string
        }
        Insert: {
          id?: string
          log_date?: string
          meal: Database["public"]["Enums"]["food_log_meal"]
          title: string
          description?: string | null
          photo_path?: string | null
          kcal: number
          protein_g?: number
          carbs_g?: number
          fat_g?: number
          fiber_g?: number | null
          processing_level?: Database["public"]["Enums"]["processing_level"] | null
          source?: string
          is_edited?: boolean
          analysis_id?: string | null
        }
        Update: {
          log_date?: string
          meal?: Database["public"]["Enums"]["food_log_meal"]
          title?: string
          description?: string | null
          kcal?: number
          protein_g?: number
          carbs_g?: number
          fat_g?: number
          fiber_g?: number | null
          processing_level?: Database["public"]["Enums"]["processing_level"] | null
          is_edited?: boolean
        }
        Relationships: [
          { foreignKeyName: "food_log_entries_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
          { foreignKeyName: "food_log_entries_analysis_id_fkey"; columns: ["analysis_id"]; isOneToOne: false; referencedRelation: "food_photo_analyses"; referencedColumns: ["id"] },
        ]
      }
      meal_plans: {
        Row: { created_at: string; id: string; notes_es: string | null; profile_id: string; updated_at: string; week_start: string }
        Insert: { created_at?: string; id?: string; notes_es?: string | null; profile_id?: string; updated_at?: string; week_start: string }
        Update: { created_at?: string; id?: string; notes_es?: string | null; profile_id?: string; updated_at?: string; week_start?: string }
        Relationships: [
          { foreignKeyName: "meal_plans_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      meal_plan_entries: {
        Row: {
          created_at: string
          day_of_week: number
          eaten_servings: number
          id: string
          is_done: boolean
          meal_type: Database["public"]["Enums"]["meal_type"]
          plan_id: string
          position: number
          recipe_id: string
          servings: number
        }
        Insert: {
          created_at?: string
          day_of_week: number
          eaten_servings?: number
          id?: string
          is_done?: boolean
          meal_type: Database["public"]["Enums"]["meal_type"]
          plan_id: string
          position?: number
          recipe_id: string
          servings?: number
        }
        Update: {
          created_at?: string
          day_of_week?: number
          eaten_servings?: number
          id?: string
          is_done?: boolean
          meal_type?: Database["public"]["Enums"]["meal_type"]
          plan_id?: string
          position?: number
          recipe_id?: string
          servings?: number
        }
        Relationships: [
          { foreignKeyName: "meal_plan_entries_plan_id_fkey"; columns: ["plan_id"]; isOneToOne: false; referencedRelation: "meal_plans"; referencedColumns: ["id"] },
          { foreignKeyName: "meal_plan_entries_recipe_id_fkey"; columns: ["recipe_id"]; isOneToOne: false; referencedRelation: "recipes"; referencedColumns: ["id"] },
        ]
      }
      packaged_product_allergens: {
        Row: { allergen_code: string; product_id: string }
        Insert: { allergen_code: string; product_id: string }
        Update: { allergen_code?: string; product_id?: string }
        Relationships: [
          { foreignKeyName: "packaged_product_allergens_allergen_code_fkey"; columns: ["allergen_code"]; isOneToOne: false; referencedRelation: "allergens"; referencedColumns: ["code"] },
          { foreignKeyName: "packaged_product_allergens_product_id_fkey"; columns: ["product_id"]; isOneToOne: false; referencedRelation: "packaged_products"; referencedColumns: ["id"] },
        ]
      }
      food_additives: {
        Row: {
          code: string
          name_es: string
          risk: Database["public"]["Enums"]["additive_risk"]
          note_es: string | null
          updated_at: string
        }
        Insert: {
          code: string
          name_es: string
          risk?: Database["public"]["Enums"]["additive_risk"]
          note_es?: string | null
          updated_at?: string
        }
        Update: Partial<Database["public"]["Tables"]["food_additives"]["Insert"]>
        Relationships: []
      }
      packaged_products: {
        Row: {
          aisle: Database["public"]["Enums"]["supermarket_aisle"]
          barcode: string
          brand: string | null
          carbs_100g: number | null
          classification_reason_es: string | null
          created_at: string
          fat_100g: number | null
          fiber_100g: number | null
          id: string
          image_path: string | null
          ingredient_id: string | null
          ingredients_text: string | null
          kcal_100g: number | null
          name_es: string
          processing_level: Database["public"]["Enums"]["processing_level"] | null
          protein_100g: number | null
          reviewed_at: string | null
          salt_100g: number | null
          sat_fat_100g: number | null
          source: string
          sugar_100g: number | null
          updated_at: string
          quantity: string | null
          nutriscore_grade: string | null
          nova_group: number | null
          additive_codes: string[]
          categories_tags: string[]
          realfood_score: number | null
          off_fetched_at: string | null
        }
        Insert: {
          aisle?: Database["public"]["Enums"]["supermarket_aisle"]
          barcode: string
          quantity?: string | null
          nutriscore_grade?: string | null
          nova_group?: number | null
          additive_codes?: string[]
          categories_tags?: string[]
          realfood_score?: number | null
          off_fetched_at?: string | null
          brand?: string | null
          carbs_100g?: number | null
          classification_reason_es?: string | null
          created_at?: string
          fat_100g?: number | null
          fiber_100g?: number | null
          id?: string
          image_path?: string | null
          ingredient_id?: string | null
          ingredients_text?: string | null
          kcal_100g?: number | null
          name_es: string
          processing_level?: Database["public"]["Enums"]["processing_level"] | null
          protein_100g?: number | null
          reviewed_at?: string | null
          salt_100g?: number | null
          sat_fat_100g?: number | null
          source?: string
          sugar_100g?: number | null
          updated_at?: string
        }
        Update: Partial<Database["public"]["Tables"]["packaged_products"]["Insert"]>
        Relationships: [
          { foreignKeyName: "packaged_products_ingredient_id_fkey"; columns: ["ingredient_id"]; isOneToOne: false; referencedRelation: "ingredients"; referencedColumns: ["id"] },
        ]
      }
      photo_recipe_scans: {
        Row: {
          completed_at: string | null
          created_at: string
          detected_items: Json
          error_message: string | null
          id: string
          input_tokens: number | null
          mode: "ingredients" | "dish"
          model: string | null
          notes: string | null
          output_tokens: number | null
          photo_paths: string[]
          profile_id: string
          recipe_id: string | null
          servings: number
          status: "pending" | "completed" | "failed"
        }
        Insert: {
          id?: string
          mode?: "ingredients" | "dish"
          notes?: string | null
          photo_paths: string[]
          servings?: number
        }
        Update: {
          completed_at?: string | null
          detected_items?: Json
          error_message?: string | null
          input_tokens?: number | null
          model?: string | null
          output_tokens?: number | null
          recipe_id?: string | null
          status?: "pending" | "completed" | "failed"
        }
        Relationships: [
          { foreignKeyName: "photo_recipe_scans_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
          { foreignKeyName: "photo_recipe_scans_recipe_id_fkey"; columns: ["recipe_id"]; isOneToOne: false; referencedRelation: "recipes"; referencedColumns: ["id"] },
        ]
      }
      product_scans: {
        Row: { id: number; product_id: string; profile_id: string; scanned_at: string }
        Insert: { id?: never; product_id: string; profile_id: string; scanned_at?: string }
        Update: { id?: never; product_id?: string; profile_id?: string; scanned_at?: string }
        Relationships: [
          { foreignKeyName: "product_scans_product_id_fkey"; columns: ["product_id"]; isOneToOne: false; referencedRelation: "packaged_products"; referencedColumns: ["id"] },
          { foreignKeyName: "product_scans_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      profile_allergens: {
        Row: { allergen_code: string; profile_id: string }
        Insert: { allergen_code: string; profile_id: string }
        Update: { allergen_code?: string; profile_id?: string }
        Relationships: [
          { foreignKeyName: "profile_allergens_allergen_code_fkey"; columns: ["allergen_code"]; isOneToOne: false; referencedRelation: "allergens"; referencedColumns: ["code"] },
          { foreignKeyName: "profile_allergens_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      profile_diets: {
        Row: { diet_code: string; profile_id: string }
        Insert: { diet_code: string; profile_id: string }
        Update: { diet_code?: string; profile_id?: string }
        Relationships: [
          { foreignKeyName: "profile_diets_diet_code_fkey"; columns: ["diet_code"]; isOneToOne: false; referencedRelation: "diets"; referencedColumns: ["code"] },
          { foreignKeyName: "profile_diets_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      profile_equipment: {
        Row: { equipment_code: string; profile_id: string }
        Insert: { equipment_code: string; profile_id: string }
        Update: { equipment_code?: string; profile_id?: string }
        Relationships: [
          { foreignKeyName: "profile_equipment_equipment_code_fkey"; columns: ["equipment_code"]; isOneToOne: false; referencedRelation: "kitchen_equipment"; referencedColumns: ["code"] },
          { foreignKeyName: "profile_equipment_profile_id_fkey"; columns: ["profile_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
      profiles: {
        Row: {
          activity_level: Database["public"]["Enums"]["activity_level"] | null
          avatar_path: string | null
          birth_date: string | null
          created_at: string
          default_servings: number
          display_name: string | null
          goal: Database["public"]["Enums"]["nutrition_goal"]
          height_cm: number | null
          id: string
          meals_per_day: number
          onboarding_completed: boolean
          role: Database["public"]["Enums"]["user_role"]
          sex: Database["public"]["Enums"]["biological_sex"] | null
          updated_at: string
          weight_kg: number | null
        }
        Insert: {
          activity_level?: Database["public"]["Enums"]["activity_level"] | null
          avatar_path?: string | null
          birth_date?: string | null
          created_at?: string
          default_servings?: number
          display_name?: string | null
          goal?: Database["public"]["Enums"]["nutrition_goal"]
          height_cm?: number | null
          id: string
          meals_per_day?: number
          onboarding_completed?: boolean
          role?: Database["public"]["Enums"]["user_role"]
          sex?: Database["public"]["Enums"]["biological_sex"] | null
          updated_at?: string
          weight_kg?: number | null
        }
        Update: Partial<Database["public"]["Tables"]["profiles"]["Insert"]>
        Relationships: []
      }
      recipe_diets: {
        Row: { diet_code: string; recipe_id: string }
        Insert: { diet_code: string; recipe_id: string }
        Update: { diet_code?: string; recipe_id?: string }
        Relationships: [
          { foreignKeyName: "recipe_diets_diet_code_fkey"; columns: ["diet_code"]; isOneToOne: false; referencedRelation: "diets"; referencedColumns: ["code"] },
          { foreignKeyName: "recipe_diets_recipe_id_fkey"; columns: ["recipe_id"]; isOneToOne: false; referencedRelation: "recipes"; referencedColumns: ["id"] },
        ]
      }
      recipe_equipment: {
        Row: { equipment_code: string; recipe_id: string }
        Insert: { equipment_code: string; recipe_id: string }
        Update: { equipment_code?: string; recipe_id?: string }
        Relationships: [
          { foreignKeyName: "recipe_equipment_equipment_code_fkey"; columns: ["equipment_code"]; isOneToOne: false; referencedRelation: "kitchen_equipment"; referencedColumns: ["code"] },
          { foreignKeyName: "recipe_equipment_recipe_id_fkey"; columns: ["recipe_id"]; isOneToOne: false; referencedRelation: "recipes"; referencedColumns: ["id"] },
        ]
      }
      recipe_ingredients: {
        Row: {
          created_at: string
          grams: number
          id: string
          ingredient_id: string
          is_optional: boolean
          position: number
          preparation_es: string | null
          quantity: number
          recipe_id: string
          unit: Database["public"]["Enums"]["measure_unit"]
        }
        Insert: {
          created_at?: string
          grams?: number
          id?: string
          ingredient_id: string
          is_optional?: boolean
          position?: number
          preparation_es?: string | null
          quantity: number
          recipe_id: string
          unit?: Database["public"]["Enums"]["measure_unit"]
        }
        Update: Partial<Database["public"]["Tables"]["recipe_ingredients"]["Insert"]>
        Relationships: [
          { foreignKeyName: "recipe_ingredients_ingredient_id_fkey"; columns: ["ingredient_id"]; isOneToOne: false; referencedRelation: "ingredients"; referencedColumns: ["id"] },
          { foreignKeyName: "recipe_ingredients_recipe_id_fkey"; columns: ["recipe_id"]; isOneToOne: false; referencedRelation: "recipes"; referencedColumns: ["id"] },
        ]
      }
      recipes: {
        Row: {
          author_id: string | null
          carbs_per_serving: number
          cook_minutes: number
          cost_per_serving: number | null
          created_at: string
          description: string | null
          difficulty: Database["public"]["Enums"]["recipe_difficulty"]
          fat_per_serving: number
          fiber_per_serving: number
          id: string
          image_path: string | null
          is_public: boolean
          is_vegan: boolean
          is_vegetarian: boolean
          kcal_per_serving: number
          meal_types: Database["public"]["Enums"]["meal_type"][]
          prep_minutes: number
          processing_level: Database["public"]["Enums"]["processing_level"]
          protein_per_serving: number
          published_at: string | null
          search_vector: unknown
          servings: number
          slug: string
          status: Database["public"]["Enums"]["recipe_status"]
          steps: Json
          sugar_per_serving: number
          tips_es: string | null
          title: string
          total_minutes: number | null
          updated_at: string
        }
        Insert: {
          author_id?: string | null
          cook_minutes?: number
          description?: string | null
          difficulty?: Database["public"]["Enums"]["recipe_difficulty"]
          image_path?: string | null
          is_public?: boolean
          meal_types?: Database["public"]["Enums"]["meal_type"][]
          prep_minutes?: number
          servings?: number
          slug?: string
          status?: Database["public"]["Enums"]["recipe_status"]
          steps?: Json
          tips_es?: string | null
          title: string
        }
        Update: Partial<Omit<Database["public"]["Tables"]["recipes"]["Insert"], "author_id">>
        Relationships: [
          { foreignKeyName: "recipes_author_id_fkey"; columns: ["author_id"]; isOneToOne: false; referencedRelation: "profiles"; referencedColumns: ["id"] },
        ]
      }
    }
    Views: {
      recipe_allergens: {
        Row: { allergen_code: string | null; recipe_id: string | null }
        Relationships: [
          { foreignKeyName: "ingredient_allergens_allergen_code_fkey"; columns: ["allergen_code"]; isOneToOne: false; referencedRelation: "allergens"; referencedColumns: ["code"] },
          { foreignKeyName: "recipe_ingredients_recipe_id_fkey"; columns: ["recipe_id"]; isOneToOne: false; referencedRelation: "recipes"; referencedColumns: ["id"] },
        ]
      }
    }
    Functions: {
      record_product_scan: {
        Args: {
          p_barcode: string
          p_name_es: string
          p_brand: string | null
          p_image_url: string | null
          p_quantity: string | null
          p_ingredients_text: string | null
          p_processing_level: Database["public"]["Enums"]["processing_level"] | null
          p_reason_es: string | null
          p_nutriscore_grade: string | null
          p_nova_group: number | null
          p_additive_codes: string[]
          p_categories_tags: string[]
          p_realfood_score: number | null
          p_kcal_100g: number | null
          p_protein_100g: number | null
          p_fat_100g: number | null
          p_sat_fat_100g: number | null
          p_carbs_100g: number | null
          p_sugar_100g: number | null
          p_fiber_100g: number | null
          p_salt_100g: number | null
        }
        Returns: string
      }
      calculate_nutrition_targets: {
        Args: {
          p_sex: Database["public"]["Enums"]["biological_sex"] | null
          p_birth_date: string | null
          p_height_cm: number | null
          p_weight_kg: number | null
          p_activity_level: Database["public"]["Enums"]["activity_level"] | null
          p_goal?: Database["public"]["Enums"]["nutrition_goal"]
          p_on_date?: string
        }
        Returns: {
          age_years: number | null
          bmr_kcal: number | null
          tdee_kcal: number | null
          target_kcal: number | null
          protein_g: number | null
          fat_g: number | null
          carbs_g: number | null
          missing_fields: string[]
        }[]
      }
      generate_shopping_list: {
        Args: { p_week_start: string }
        Returns: string
      }
      add_water: {
        Args: { p_date: string; p_ml: number }
        Returns: number
      }
      get_my_food_log_totals: {
        Args: { p_from: string; p_to: string }
        Returns: {
          day: string
          entries: number
          kcal: number
          protein_g: number
          carbs_g: number
          fat_g: number
        }[]
      }
      get_my_daily_log: {
        Args: { p_from: string; p_to: string }
        Returns: {
          day: string
          meals_planned: number
          meals_done: number
          planned_kcal: number
          eaten_kcal: number
          eaten_protein: number
          eaten_carbs: number
          eaten_fat: number
          water_ml: number
        }[]
      }
      generate_meal_plan: {
        Args: { p_week_start: string; p_replace?: boolean }
        Returns: string
      }
      get_meal_plan_day_totals: {
        Args: { p_plan_id: string }
        Returns: {
          day_of_week: number
          kcal: number
          protein_g: number
          carbs_g: number
          fat_g: number
          fiber_g: number
          cost_eur: number
          missing_price: boolean
          meals: number
        }[]
      }
      get_my_nutrition_targets: {
        Args: Record<PropertyKey, never>
        Returns: {
          age_years: number | null
          bmr_kcal: number | null
          tdee_kcal: number | null
          target_kcal: number | null
          protein_g: number | null
          fat_g: number | null
          carbs_g: number | null
          missing_fields: string[]
        }[]
      }
      get_scaled_recipe_ingredients: {
        Args: { p_recipe_id: string; p_servings: number }
        Returns: {
          aisle: Database["public"]["Enums"]["supermarket_aisle"]
          grams: number
          ingredient_id: string
          is_optional: boolean
          name_es: string
          preparation_es: string | null
          processing_level: Database["public"]["Enums"]["processing_level"]
          quantity: number
          unit: Database["public"]["Enums"]["measure_unit"]
        }[]
      }
      search_recipes: {
        Args: {
          p_query?: string | null
          p_meal_type?: Database["public"]["Enums"]["meal_type"] | null
          p_max_minutes?: number | null
          p_max_kcal?: number | null
          p_min_protein?: number | null
          p_max_cost?: number | null
          p_processing_levels?: Database["public"]["Enums"]["processing_level"][] | null
          p_diets?: string[] | null
          p_exclude_allergens?: string[] | null
          p_equipment?: string[] | null
          p_only_favorites?: boolean
          p_apply_profile?: boolean
          p_sort?: string
          p_limit?: number
          p_offset?: number
        }
        Returns: {
          id: string
          slug: string
          title: string
          description: string | null
          image_path: string | null
          total_minutes: number
          servings: number
          difficulty: Database["public"]["Enums"]["recipe_difficulty"]
          meal_types: Database["public"]["Enums"]["meal_type"][]
          kcal_per_serving: number
          protein_per_serving: number
          carbs_per_serving: number
          fat_per_serving: number
          cost_per_serving: number | null
          processing_level: Database["public"]["Enums"]["processing_level"]
          is_vegan: boolean
          is_vegetarian: boolean
          published_at: string | null
          rank: number
          total_count: number
        }[]
      }
    }
    Enums: {
      additive_risk: "none" | "low" | "moderate" | "high"
      activity_level: "sedentary" | "light" | "moderate" | "active" | "very_active"
      biological_sex: "male" | "female"
      meal_type: "breakfast" | "lunch" | "snack" | "dinner"
      food_log_meal: "breakfast" | "lunch" | "dinner" | "extra"
      measure_unit: "g" | "kg" | "ml" | "l" | "unit" | "tbsp" | "tsp" | "pinch"
      nutrition_goal: "fat_loss" | "maintenance" | "muscle_gain"
      processing_level: "real_food" | "acceptable_processed" | "ultra_processed"
      recipe_difficulty: "easy" | "medium" | "hard"
      recipe_status: "draft" | "published" | "archived"
      supermarket_aisle: "produce" | "meat_fish" | "dairy_eggs" | "refrigerated" | "bakery" | "pantry" | "frozen" | "other"
      user_role: "user" | "editor" | "admin"
    }
    CompositeTypes: {
      [_ in never]: never
    }
  }
}

type PublicSchema = Database["public"]

export type Tables<T extends keyof (PublicSchema["Tables"] & PublicSchema["Views"])> =
  (PublicSchema["Tables"] & PublicSchema["Views"])[T] extends { Row: infer R } ? R : never

export type TablesInsert<T extends keyof PublicSchema["Tables"]> = PublicSchema["Tables"][T]["Insert"]
export type TablesUpdate<T extends keyof PublicSchema["Tables"]> = PublicSchema["Tables"][T]["Update"]
export type Enums<T extends keyof PublicSchema["Enums"]> = PublicSchema["Enums"][T]
