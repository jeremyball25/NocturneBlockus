package com.brand.blockus.itemgroups.content;

import com.brand.blockus.itemgroups.BlockusItemGroups;
import com.brand.blockus.registry.content.BlockusBlocks;
import com.brand.blockus.registry.content.bundles.*;
import com.brand.blockus.utils.helper.BlockOrder;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroupEntries;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.level.block.Block;

import java.util.Collection;

public class ColoredGroups {


    public static void init() {
    }

    public static void addBSSW(FabricItemGroupEntries entries, BSSWBundle bsswBundle) {
        for (Block block : bsswBundle.all()) {
            entries.accept(block);
        }
    }

    public static void addBSSW(FabricItemGroupEntries entries, StainedBSSWBundle stainedBssw) {
        for (DyeColor dyeColor : BlockOrder.COLOR) {
            addBSSW(entries, stainedBssw.colorMap().get(dyeColor));
        }
    }

    public static void add(FabricItemGroupEntries entries, Collection<Block> blocks) {
        for (Block block : blocks) {
            entries.accept(block);
        }
    }

    public static void add(FabricItemGroupEntries entries, StainedBlockBundle stainedBlock) {
        for (DyeColor dyeColor : BlockOrder.COLOR) {
            entries.accept(stainedBlock.colorMap().get(dyeColor));
        }
    }
}
