package com.brand.blockus.datagen.family;

import com.google.common.collect.Maps;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.data.BlockFamily;
import net.minecraft.world.level.block.Block;

import java.util.Map;
import java.util.stream.Stream;

public class BlockusFamilies {
    public static final Map<Block, BlockFamily> BASE_BLOCKS_TO_FAMILIES = Maps.newHashMap();

    static {}

    public static BlockFamily.Builder register(Block baseBlock) {
        BlockFamily.Builder builder = new BlockFamily.Builder(baseBlock);
        BlockFamily blockFamily = BASE_BLOCKS_TO_FAMILIES.put(baseBlock, builder.getFamily());
        if (blockFamily != null) {
            throw new IllegalStateException("Duplicate family definition for " + BuiltInRegistries.BLOCK.getKey(baseBlock));
        } else {
            return builder;
        }
    }

    public static Stream<BlockFamily> getAllFamilies() {
        return BASE_BLOCKS_TO_FAMILIES.values().stream();
    }

    public static class CopperFamily {
        public final BlockFamily unwaxed;
        public final BlockFamily waxed;

        public CopperFamily(BlockFamily unwaxed, BlockFamily waxed) {
            this.unwaxed = unwaxed;
            this.waxed = waxed;
        }
    }
}
