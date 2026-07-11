import hashlib
from typing import List, Optional
from pydantic import BaseModel, Field

class FoodCaloriesServing(BaseModel):
    carbohydrates: Optional[str] = "Unknown"
    protein: Optional[str] = "Unknown"
    fat: Optional[str] = "Unknown"

class FoodFeatures(BaseModel):
    taste: Optional[str] = "Unknown"
    texture: Optional[str] = "Unknown"
    appearance: Optional[str] = "Unknown"
    preparation: Optional[str] = "Unknown"
    serving_type: Optional[str] = "Unknown"

class FoodItem(BaseModel):
    food_id: str = ""
    food_name: str
    food_description: str = ""
    food_calories_per_serving: int = 0
    food_nutritional_factors: FoodCaloriesServing = Field(default_factory=FoodCaloriesServing)
    food_ingredients: List[str] = Field(default_factory=list)
    cuisine_type: str = "Unknown"
    cooking_method: str = ""
    food_health_benefits: str = ""
    food_features: FoodFeatures = Field(default_factory=FoodFeatures)
    taste_profile: str = ""

    def get_deterministic_id(self) -> str:
        """Generate a deterministic MD5 hash based on food_id and name."""
        unique_string = f"{self.food_id} | {self.food_name.lower().strip()}"
        return hashlib.md5(unique_string.encode('utf-8')).hexdigest()

    def to_embedding_text(self) -> str:
        """Construct comprehensive string representation for semantic embedding generation."""
        text = f"Name: {self.food_name}. "
        if self.food_description:
            text += f"Description: {self.food_description}. "
        if self.food_ingredients:
            text += f"Ingredients: {', '.join(self.food_ingredients)}. "
        text += f"Cuisine: {self.cuisine_type}. "
        if self.cooking_method:
            text += f"Cooking method: {self.cooking_method}. "
        if self.taste_profile:
            text += f"Taste and features: {self.taste_profile}. "
        if self.food_health_benefits:
            text += f"Health benefits: {self.food_health_benefits}. "
        
        # Format the structured nutritional factors
        nut_factors = self.food_nutritional_factors
        text += f"Nutrition: Carbs: {nut_factors.carbohydrates}, Protein: {nut_factors.protein}, Fat: {nut_factors.fat}."
        return text