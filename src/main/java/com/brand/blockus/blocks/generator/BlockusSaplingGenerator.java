package com.brand.blockus.blocks.generator;

import com.brand.blockus.worldgen.BlockusWorldgenFeatures;
import net.minecraft.resources.ResourceKey;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.block.grower.AbstractTreeGrower;
import net.minecraft.world.level.levelgen.feature.ConfiguredFeature;

public final class BlockusSaplingGenerator {

    public static final AbstractTreeGrower WHITE_OAK = new AbstractTreeGrower() {
        @Override
        protected ResourceKey<ConfiguredFeature<?, ?>> getConfiguredFeature(RandomSource random, boolean largeTree) {
            return BlockusWorldgenFeatures.WHITE_OAK;
        }
    };

    public static final AbstractTreeGrower LEGACY_OAK = new AbstractTreeGrower() {
        @Override
        protected ResourceKey<ConfiguredFeature<?, ?>> getConfiguredFeature(RandomSource random, boolean largeTree) {
            return BlockusWorldgenFeatures.LEGACY_OAK;
        }
    };
}
