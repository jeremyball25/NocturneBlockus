package com.brand.blockus.itemgroups.content;

import com.brand.blockus.itemgroups.BlockusItemGroups;
import com.brand.blockus.registry.content.bundles.BSSWBundle;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroupEntries;
import net.fabricmc.fabric.api.itemgroup.v1.ItemGroupEvents;
import net.minecraft.world.level.block.Block;

import java.util.Collection;

import static com.brand.blockus.registry.content.BlockusBlocks.*;

public class BuildingBlocksGroup {

    public static void init() {
        ItemGroupEvents.modifyEntriesEvent(BlockusItemGroups.BLOCKUS_TRIMMED).register((entries) -> {
            // Tuff
            addBssw(entries, MOSSY_TUFF_BRICKS);
            addBssw(entries, TUFF_TILES);
            entries.accept(CRACKED_TUFF_BRICKS);
            entries.accept(CARVED_TUFF_BRICKS);
            entries.accept(HERRINGBONE_TUFF_BRICKS);
            entries.accept(TUFF_CIRCULAR_PAVING);
            entries.accept(TUFF_PILLAR);

            // Deepslate
            addBssw(entries, COBBLED_DEEPSLATE_BRICKS);
            addBssw(entries, MOSSY_DEEPSLATE_BRICKS);
            entries.accept(DEEPSLATE_PILLAR);
            entries.accept(HERRINGBONE_DEEPSLATE_BRICKS);
            entries.accept(DEEPSLATE_CIRCULAR_PAVING);
            entries.accept(STURDY_DEEPSLATE);

            // Sculk
            addBssw(entries, POLISHED_SCULK);
            addBssw(entries, SCULK_BRICKS);
            entries.accept(CHISELED_SCULK_BRICKS);
            entries.accept(SCULK_PILLAR);
            entries.accept(POLISHED_SCULK_PRESSURE_PLATE);
            entries.accept(POLISHED_SCULK_BUTTON);

            // Obsidian
            addBssw(entries, OBSIDIAN_BRICKS);
            addBssw(entries, SMALL_OBSIDIAN_BRICKS);
            entries.accept(CRACKED_OBSIDIAN_BRICKS);
            entries.accept(OBSIDIAN_PILLAR);
            entries.accept(OBSIDIAN_CIRCULAR_PAVING);
            entries.accept(OBSIDIAN_REINFORCED_DOOR);
            entries.accept(OBSIDIAN_REINFORCED_TRAPDOOR);
            entries.accept(GLOWING_OBSIDIAN);
            entries.accept(OBSIDIAN_PRESSURE_PLATE);

            // Snow
            addBssw(entries, SNOW_BRICKS);
            entries.accept(SNOW_PILLAR);

            // Ice
            entries.accept(ICE_BRICKS);
            entries.accept(ICE_BRICK_WALL);
            entries.accept(ICE_PILLAR);

            // Magma
            addBssw(entries, MAGMA_BRICKS);
            addBssw(entries, SMALL_MAGMA_BRICKS);
            entries.accept(CHISELED_MAGMA_BRICKS);

            // Blaze
            addBssw(entries, BLAZE_BRICKS);
            entries.accept(BLAZE_PILLAR);
            entries.accept(BLAZE_LANTERN);

            // Netherrack
            addBssw(entries, POLISHED_NETHERRACK);
            addBssw(entries, NETHERRACK_BRICKS);
            entries.accept(NETHERRACK_CIRCULAR_PAVING);
            entries.accept(POLISHED_NETHERRACK_PRESSURE_PLATE);
            entries.accept(POLISHED_NETHERRACK_BUTTON);

            // Bluestone
            addBssw(entries, BLUESTONE);
            addBssw(entries, POLISHED_BLUESTONE);
            addBssw(entries, BLUESTONE_BRICKS);
            addBssw(entries, SMALL_BLUESTONE_BRICKS);
            addBssw(entries, BLUESTONE_TILES);
            entries.accept(CHISELED_BLUESTONE);
            entries.accept(CHISELED_BLUESTONE_BRICKS);
            entries.accept(CHISELED_BLUESTONE_PILLAR);
            entries.accept(BLUESTONE_SQUARES);
            entries.accept(BLUESTONE_CIRCULAR_PAVING);
            entries.accept(BLUESTONE_LINES);
            entries.accept(BLUESTONE_PILLAR);
            entries.accept(BLUESTONE_PRESSURE_PLATE);
            entries.accept(BLUESTONE_BUTTON);

            // Viridite
            addBssw(entries, VIRIDITE);
            addBssw(entries, POLISHED_VIRIDITE);
            addBssw(entries, VIRIDITE_BRICKS);
            addBssw(entries, SMALL_VIRIDITE_BRICKS);
            addBssw(entries, VIRIDITE_TILES);
            entries.accept(CHISELED_VIRIDITE);
            entries.accept(CHISELED_VIRIDITE_BRICKS);
            entries.accept(CHISELED_VIRIDITE_PILLAR);
            entries.accept(VIRIDITE_SQUARES);
            entries.accept(VIRIDITE_CIRCULAR_PAVING);
            entries.accept(VIRIDITE_LINES);
            entries.accept(VIRIDITE_PILLAR);
            entries.accept(VIRIDITE_PRESSURE_PLATE);
            entries.accept(VIRIDITE_BUTTON);

            // Purpur
            addBssw(entries, PURPUR_BRICKS);
            addBssw(entries, SMALL_PURPUR_BRICKS);
            addBssw(entries, POLISHED_PURPUR);
            entries.accept(CHISELED_PURPUR);
            entries.accept(PURPUR_SQUARES);
            entries.accept(PURPUR_LINES);

            // Phantom Purpur
            addBssw(entries, PHANTOM_PURPUR_BRICKS);
            addBssw(entries, SMALL_PHANTOM_PURPUR_BRICKS);
            addBssw(entries, PHANTOM_PURPUR_BLOCK);
            addBssw(entries, POLISHED_PHANTOM_PURPUR);
            entries.accept(PHANTOM_PURPUR_PILLAR);
            entries.accept(CHISELED_PHANTOM_PURPUR);
            entries.accept(PHANTOM_PURPUR_SQUARES);
            entries.accept(PHANTOM_PURPUR_LINES);

            // Paper
            entries.accept(PAPER_BLOCK);
            entries.accept(BURNT_PAPER_BLOCK);
            entries.accept(FRAMED_PAPER_BLOCK);
            entries.accept(PAPER_WALL);
            entries.accept(PAPER_DOOR);
            entries.accept(PAPER_TRAPDOOR);
            entries.accept(PAPER_LAMP);

            // Redstone Lamps
            ColoredGroups.add(entries, STAINED_REDSTONE_LAMP);
            entries.accept(REDSTONE_LAMP_LIT);
            ColoredGroups.add(entries, STAINED_REDSTONE_LAMP_LIT);
            entries.accept(RAINBOW_LAMP);
            entries.accept(RAINBOW_LAMP_LIT);

            // Lanterns
            entries.accept(LANTERN_BLOCK);
            entries.accept(SOUL_LANTERN_BLOCK);
            entries.accept(REDSTONE_LANTERN);
            entries.accept(REDSTONE_LANTERN_BLOCK);
            entries.accept(SOUL_O_LANTERN);
            entries.accept(COPPER_JACK_O_LANTERN);
            entries.accept(REDSTONE_O_LANTERN);

            // Special
            entries.accept(NETHER_STAR_BLOCK);
            entries.accept(STARS_BLOCK);
            entries.accept(COMPANION_CUBE);
            entries.accept(WEIGHT_STORAGE_CUBE);
        });
    }

    public static void addBssw(FabricItemGroupEntries entries, BSSWBundle bsswBundle) {
        for (Block block : bsswBundle.all()) {
            entries.accept(block);
        }
    }

    public static void add(FabricItemGroupEntries entries, Collection<Block> blocks) {
        for (Block block : blocks) {
            entries.accept(block);
        }
    }
}
