package com.brand.blockus.itemgroups;

import com.brand.blockus.Blockus;
import com.brand.blockus.registry.content.BlockusBlocks;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.ItemStack;

public class BlockusItemGroups {

    public static final ResourceKey<CreativeModeTab> BLOCKUS_TRIMMED = ResourceKey.create(Registries.CREATIVE_MODE_TAB, Blockus.id("blockus_trimmed"));

    public static void init() {
        Registry.register(BuiltInRegistries.CREATIVE_MODE_TAB, BLOCKUS_TRIMMED, FabricItemGroup.builder()
            .title(Component.literal("Blockus Trimmed"))
            .icon(() -> new ItemStack(BlockusBlocks.BLAZE_BRICKS.block()))
            .build()
        );
    }
}
