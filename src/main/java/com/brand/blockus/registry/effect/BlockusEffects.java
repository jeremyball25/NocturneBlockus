package com.brand.blockus.registry.effect;

import com.brand.blockus.Blockus;
import net.minecraft.core.Holder;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;

import java.nio.charset.StandardCharsets;
import java.util.UUID;

public class BlockusEffects {
    public static final Holder<MobEffect> ASPHALT_SPRINT = register("asphalt_sprint",
        new AsphaltStatusEffect().addAttributeModifier(Attributes.MOVEMENT_SPEED,
            UUID.nameUUIDFromBytes("effect.blockus.asphalt_sprint".getBytes(StandardCharsets.UTF_8)).toString(),
            0.40D, AttributeModifier.Operation.MULTIPLY_TOTAL));

    public static Holder<MobEffect> register(String name, MobEffect effect) {
        return Registry.registerForHolder(BuiltInRegistries.MOB_EFFECT, Blockus.id(name), effect);
    }
}
