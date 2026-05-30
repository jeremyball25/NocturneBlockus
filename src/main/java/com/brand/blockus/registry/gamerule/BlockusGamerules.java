package com.brand.blockus.registry.gamerule;

import net.fabricmc.fabric.api.gamerule.v1.GameRuleFactory;
import net.fabricmc.fabric.api.gamerule.v1.GameRuleRegistry;
import net.minecraft.world.level.GameRules;

public class BlockusGamerules {

    public static final GameRules.Key<GameRules.BooleanValue> ENABLE_ASPHALT_SPRINT =
        GameRuleRegistry.register("enable_asphalt_sprint", GameRules.Category.MISC,
            GameRuleFactory.createBooleanRule(true));
}
