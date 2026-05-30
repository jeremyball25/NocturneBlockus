package com.brand.blockus.worldgen;

import com.brand.blockus.Blockus;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.level.levelgen.feature.ConfiguredFeature;
import net.minecraft.world.level.levelgen.placement.PlacedFeature;

public class BlockusWorldgenFeatures {

    public static final ResourceKey<ConfiguredFeature<?, ?>> LIMESTONE = configured("ore_limestone");
    public static final ResourceKey<PlacedFeature> PLACED_LIMESTONE_UPPER = placed("ore_limestone_upper");
    public static final ResourceKey<PlacedFeature> PLACED_LIMESTONE_LOWER = placed("ore_limestone_lower");

    public static final ResourceKey<ConfiguredFeature<?, ?>> MARBLE = configured("ore_marble");
    public static final ResourceKey<PlacedFeature> PLACED_MARBLE = placed("ore_marble");

    public static final ResourceKey<ConfiguredFeature<?, ?>> BLUESTONE = configured("ore_bluestone");
    public static final ResourceKey<PlacedFeature> PLACED_BLUESTONE = placed("ore_bluestone");

    public static final ResourceKey<ConfiguredFeature<?, ?>> VIRIDITE = configured("ore_viridite");
    public static final ResourceKey<PlacedFeature> PLACED_VIRIDITE = placed("ore_viridite");

    public static final ResourceKey<ConfiguredFeature<?, ?>> VIRIDITE_EXTRA = configured("ore_viridite_extra");
    public static final ResourceKey<PlacedFeature> PLACED_VIRIDITE_EXTRA = placed("ore_viridite_extra");

    public static final ResourceKey<ConfiguredFeature<?, ?>> WHITE_OAK = configured("white_oak");
    public static final ResourceKey<PlacedFeature> PLACED_WHITE_OAK = placed("white_oak");
    public static final ResourceKey<PlacedFeature> PLACED_WHITE_OAK_RARE = placed("white_oak_rare");
    public static final ResourceKey<PlacedFeature> WHITE_OAK_CHECKED = placed("white_oak_checked");

    public static final ResourceKey<ConfiguredFeature<?, ?>> LEGACY_OAK = configured("legacy_oak");
    public static final ResourceKey<PlacedFeature> LEGACY_OAK_CHECKED = placed("legacy_oak_checked");

    public static final ResourceKey<ConfiguredFeature<?, ?>> RAINBOW_ROSE = configured("rainbow_rose");
    public static final ResourceKey<PlacedFeature> PLACED_RAINBOW_ROSE = placed("rainbow_rose");

    public static void registerConfiguredFeature() {
        // Worldgen stubbed out for 1.20.1 port
    }

    public static ResourceKey<ConfiguredFeature<?, ?>> configured(String name) {
        return ResourceKey.create(Registries.CONFIGURED_FEATURE, Blockus.id(name));
    }

    public static ResourceKey<PlacedFeature> placed(String name) {
        return ResourceKey.create(Registries.PLACED_FEATURE, Blockus.id(name));
    }
}
