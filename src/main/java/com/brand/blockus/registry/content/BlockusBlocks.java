package com.brand.blockus.registry.content;

import com.brand.blockus.blocks.base.*;
import com.brand.blockus.blocks.base.amethyst.AmethystLampBlock;
import com.brand.blockus.blocks.base.amethyst.AmethystPillarBlock;
import com.brand.blockus.blocks.base.redstone.RedstoneLantern;
import com.brand.blockus.blocks.base.redstone.RedstonePumpkinBlock;
import com.brand.blockus.registry.content.bundles.BSSWBundle;
import com.brand.blockus.registry.content.bundles.StainedBlockBundle;
import com.brand.blockus.utils.helper.BlockFactory;
import com.brand.blockus.utils.helper.BlockMaps;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.properties.BlockSetType;
import net.minecraft.world.level.block.state.properties.NoteBlockInstrument;
import net.minecraft.world.level.material.MapColor;
import net.minecraft.world.level.material.PushReaction;

public class BlockusBlocks extends BlockFactory {

    // Tuff
    public static final BSSWBundle MOSSY_TUFF_BRICKS = BSSWBundle.of("mossy_tuff_bricks", Blocks.TUFF).register();
    public static final BSSWBundle TUFF_TILES = BSSWBundle.of("tuff_tiles", Blocks.TUFF).register();
    public static final Block CRACKED_TUFF_BRICKS = registerCopy("cracked_tuff_bricks", Blocks.TUFF);
    public static final Block CARVED_TUFF_BRICKS = registerCopy("carved_tuff_bricks", Blocks.TUFF);
    public static final Block HERRINGBONE_TUFF_BRICKS = registerCopy("herringbone_tuff_bricks", Blocks.TUFF);
    public static final Block TUFF_CIRCULAR_PAVING = registerCopy("tuff_circular_paving", OrientableBlockBase::new, Blocks.TUFF);
    public static final Block TUFF_PILLAR = pillar("tuff", Blocks.TUFF);

    // Deepslate
    public static final BSSWBundle COBBLED_DEEPSLATE_BRICKS = BSSWBundle.of("cobbled_deepslate_bricks", Blocks.COBBLED_DEEPSLATE).register();
    public static final BSSWBundle MOSSY_DEEPSLATE_BRICKS = BSSWBundle.of("mossy_deepslate_bricks", Blocks.DEEPSLATE_BRICKS).register();
    public static final Block DEEPSLATE_PILLAR = pillar("deepslate", Blocks.POLISHED_DEEPSLATE);
    public static final Block HERRINGBONE_DEEPSLATE_BRICKS = registerCopy("herringbone_deepslate_bricks", Blocks.DEEPSLATE_BRICKS);
    public static final Block DEEPSLATE_CIRCULAR_PAVING = registerCopy("deepslate_circular_paving", OrientableBlockBase::new, Blocks.DEEPSLATE_BRICKS);
    public static final Block STURDY_DEEPSLATE = pistonProof("sturdy_deepslate", Blocks.COBBLED_DEEPSLATE);

    // Sculk
    public static final BSSWBundle POLISHED_SCULK = BSSWBundle.of("polished_sculk", Blocks.POLISHED_DEEPSLATE, MapColor.COLOR_CYAN).register();
    public static final BSSWBundle SCULK_BRICKS = BSSWBundle.of("sculk_bricks", BlockusBlocks.POLISHED_SCULK.block()).register();
    public static final Block CHISELED_SCULK_BRICKS = registerCopy("chiseled_sculk_bricks", BlockusBlocks.SCULK_BRICKS.block());
    public static final Block SCULK_PILLAR = pillar("sculk", BlockusBlocks.SCULK_BRICKS.block());

    // Amethyst
    public static final BSSWBundle POLISHED_AMETHYST = BSSWBundle.of("polished_amethyst", Blocks.AMETHYST_BLOCK).register();
    public static final BSSWBundle AMETHYST_BRICKS = BSSWBundle.of("amethyst_bricks", POLISHED_AMETHYST.block()).register();
    public static final Block CHISELED_AMETHYST = registerCopy("chiseled_amethyst", AmethystBlock::new, AMETHYST_BRICKS.block());
    public static final Block AMETHYST_PILLAR = registerCopy("amethyst_pillar", AmethystPillarBlock::new, AMETHYST_BRICKS.block());

    // Obsidian
    public static final BSSWBundle OBSIDIAN_BRICKS = BSSWBundle.of("obsidian_bricks", Blocks.OBSIDIAN, PushReaction.BLOCK).register();
    public static final BSSWBundle SMALL_OBSIDIAN_BRICKS = BSSWBundle.of("small_obsidian_bricks", OBSIDIAN_BRICKS.block()).register();
    public static final Block CRACKED_OBSIDIAN_BRICKS = registerCopy("cracked_obsidian_bricks", BlockusBlocks.OBSIDIAN_BRICKS.block());
    public static final Block OBSIDIAN_PILLAR = pillar("obsidian", BlockusBlocks.OBSIDIAN_BRICKS.block());
    public static final Block OBSIDIAN_CIRCULAR_PAVING = registerCopy("obsidian_circular_paving", OrientableBlockBase::new, BlockusBlocks.OBSIDIAN_BRICKS.block());
    public static final Block OBSIDIAN_REINFORCED_DOOR = stoneDoor("obsidian_reinforced_door", 50.0F, 1200.0F, SoundType.STONE, MapColor.COLOR_BLACK, BlockSetType.GOLD);
    public static final Block OBSIDIAN_REINFORCED_TRAPDOOR = stoneTrapdoor("obsidian_reinforced_trapdoor", 50.0F, 1200.0F, SoundType.STONE, MapColor.COLOR_BLACK, BlockSetType.GOLD);
    public static final Block GLOWING_OBSIDIAN = registerCopy("glowing_obsidian", Blocks.OBSIDIAN, properties -> properties.mapColor(MapColor.COLOR_RED).pushReaction(PushReaction.BLOCK).lightLevel((state) -> 15));

    // Snow Bricks
    public static final BSSWBundle SNOW_BRICKS = BSSWBundle.of("snow_bricks", Blocks.STONE_BRICKS, 1.0f, 3.0f, MapColor.SNOW).register();
    public static final Block SNOW_PILLAR = pillar("snow", SNOW_BRICKS.block());

    // Ice Bricks
    public static final Block ICE_BRICKS = registerOf("ice_bricks", create().mapColor(MapColor.ICE).friction(0.98F).strength(0.5F).sound(SoundType.GLASS));
    public static final Block ICE_BRICK_WALL = wall(ICE_BRICKS);
    public static final Block ICE_PILLAR = pillar("ice", ICE_BRICKS);

    // Magma Bricks
    public static final BSSWBundle MAGMA_BRICKS = BSSWBundle.of("magma_bricks", Blocks.MAGMA_BLOCK, 15).register();
    public static final BSSWBundle SMALL_MAGMA_BRICKS = BSSWBundle.of("small_magma_bricks", Blocks.MAGMA_BLOCK, 15).register();
    public static final Block CHISELED_MAGMA_BRICKS = registerCopy("chiseled_magma_bricks", BlockusBlocks.MAGMA_BRICKS.block());

    // Blaze Bricks
    public static final BSSWBundle BLAZE_BRICKS = BSSWBundle.of("blaze_bricks", Blocks.NETHER_BRICKS, 15).register();
    public static final Block BLAZE_PILLAR = pillar("blaze", BlockusBlocks.BLAZE_BRICKS.block());
    public static final Block BLAZE_LANTERN = lampBlock("blaze_lantern", 0.3F, 0.3F, SoundType.GLASS, 15, MapColor.COLOR_ORANGE);

    // Netherrack
    public static final BSSWBundle POLISHED_NETHERRACK = BSSWBundle.of("polished_netherrack", Blocks.NETHERRACK).register();
    public static final BSSWBundle NETHERRACK_BRICKS = BSSWBundle.of("netherrack_bricks", Blocks.NETHERRACK).register();
    public static final Block NETHERRACK_CIRCULAR_PAVING = registerCopy("netherrack_circular_paving", OrientableBlockBase::new, BlockusBlocks.POLISHED_NETHERRACK.block());

    // Bluestone
    public static final BSSWBundle BLUESTONE = BSSWBundle.of("bluestone", Blocks.STONE, MapColor.COLOR_CYAN).register();
    public static final BSSWBundle POLISHED_BLUESTONE = BSSWBundle.of("polished_bluestone", BlockusBlocks.BLUESTONE.block()).register();
    public static final BSSWBundle BLUESTONE_BRICKS = BSSWBundle.of("bluestone_bricks", BLUESTONE.block()).register();
    public static final BSSWBundle SMALL_BLUESTONE_BRICKS = BSSWBundle.of("small_bluestone_bricks", BLUESTONE_BRICKS.block()).register();
    public static final BSSWBundle BLUESTONE_TILES = BSSWBundle.of("bluestone_tiles", BLUESTONE_BRICKS.block()).register();
    public static final Block CHISELED_BLUESTONE = registerCopy("chiseled_bluestone", BlockusBlocks.BLUESTONE_BRICKS.block());
    public static final Block CHISELED_BLUESTONE_BRICKS = pillar2("chiseled_bluestone_bricks", BlockusBlocks.BLUESTONE_BRICKS.block());
    public static final Block CHISELED_BLUESTONE_PILLAR = pillar(BlockusBlocks.CHISELED_BLUESTONE);
    public static final Block BLUESTONE_SQUARES = registerCopy("bluestone_squares", BlockusBlocks.BLUESTONE_BRICKS.block());
    public static final Block BLUESTONE_CIRCULAR_PAVING = registerCopy("bluestone_circular_paving", OrientableBlockBase::new, BlockusBlocks.BLUESTONE_BRICKS.block());
    public static final Block BLUESTONE_LINES = pillar2("bluestone_lines", BlockusBlocks.BLUESTONE_BRICKS.block());
    public static final Block BLUESTONE_PILLAR = pillar(BlockusBlocks.BLUESTONE.block());

    // Viridite
    public static final BSSWBundle VIRIDITE = BSSWBundle.of("viridite", Blocks.DEEPSLATE, MapColor.PLANT).register();
    public static final BSSWBundle POLISHED_VIRIDITE = BSSWBundle.of("polished_viridite", BlockusBlocks.VIRIDITE.block()).register();
    public static final BSSWBundle VIRIDITE_BRICKS = BSSWBundle.of("viridite_bricks", VIRIDITE.block()).register();
    public static final BSSWBundle SMALL_VIRIDITE_BRICKS = BSSWBundle.of("small_viridite_bricks", VIRIDITE_BRICKS.block()).register();
    public static final BSSWBundle VIRIDITE_TILES = BSSWBundle.of("viridite_tiles", VIRIDITE_BRICKS.block()).register();
    public static final Block CHISELED_VIRIDITE = registerCopy("chiseled_viridite", BlockusBlocks.VIRIDITE_BRICKS.block());
    public static final Block CHISELED_VIRIDITE_BRICKS = pillar2("chiseled_viridite_bricks", BlockusBlocks.VIRIDITE_BRICKS.block());
    public static final Block CHISELED_VIRIDITE_PILLAR = pillar(BlockusBlocks.CHISELED_VIRIDITE);
    public static final Block VIRIDITE_SQUARES = registerCopy("viridite_squares", BlockusBlocks.VIRIDITE_BRICKS.block());
    public static final Block VIRIDITE_CIRCULAR_PAVING = registerCopy("viridite_circular_paving", OrientableBlockBase::new, BlockusBlocks.VIRIDITE_BRICKS.block());
    public static final Block VIRIDITE_LINES = pillar2("viridite_lines", BlockusBlocks.VIRIDITE_BRICKS.block());
    public static final Block VIRIDITE_PILLAR = pillar(BlockusBlocks.VIRIDITE.block());

    // Purpur
    public static final BSSWBundle PURPUR_BRICKS = BSSWBundle.of("purpur_bricks", Blocks.PURPUR_BLOCK).register();
    public static final BSSWBundle SMALL_PURPUR_BRICKS = BSSWBundle.of("small_purpur_bricks", Blocks.PURPUR_BLOCK).register();
    public static final BSSWBundle POLISHED_PURPUR = BSSWBundle.of("polished_purpur", Blocks.PURPUR_BLOCK).register();
    public static final Block CHISELED_PURPUR = registerCopy("chiseled_purpur", BlockusBlocks.PURPUR_BRICKS.block());
    public static final Block PURPUR_SQUARES = registerCopy("purpur_squares", BlockusBlocks.PURPUR_BRICKS.block());
    public static final Block PURPUR_LINES = pillar2("purpur_lines", BlockusBlocks.PURPUR_BRICKS.block());

    // Phantom Purpur
    public static final BSSWBundle PHANTOM_PURPUR_BRICKS = BSSWBundle.of("phantom_purpur_bricks", Blocks.PURPUR_BLOCK).register();
    public static final BSSWBundle SMALL_PHANTOM_PURPUR_BRICKS = BSSWBundle.of("small_phantom_purpur_bricks", Blocks.PURPUR_BLOCK).register();
    public static final BSSWBundle PHANTOM_PURPUR_BLOCK = BSSWBundle.of("phantom_purpur_block", Blocks.PURPUR_BLOCK).includeWall(false).register();
    public static final BSSWBundle POLISHED_PHANTOM_PURPUR = BSSWBundle.of("polished_phantom_purpur", Blocks.PURPUR_BLOCK).register();
    public static final Block PHANTOM_PURPUR_PILLAR = pillar("phantom_purpur", Blocks.PURPUR_PILLAR);
    public static final Block CHISELED_PHANTOM_PURPUR = registerCopy("chiseled_phantom_purpur", BlockusBlocks.PHANTOM_PURPUR_BRICKS.block());
    public static final Block PHANTOM_PURPUR_SQUARES = registerCopy("phantom_purpur_squares", BlockusBlocks.PHANTOM_PURPUR_BRICKS.block());
    public static final Block PHANTOM_PURPUR_LINES = pillar2("phantom_purpur_lines", BlockusBlocks.PHANTOM_PURPUR_BRICKS.block());

    // Paper
    public static final Block PAPER_BLOCK = registerOf("paper_block", create().mapColor(MapColor.QUARTZ).strength(0.1f, 0.8f).sound(SoundType.GRASS));
    public static final Block BURNT_PAPER_BLOCK = registerOf("burnt_paper_block", create().mapColor(MapColor.STONE).strength(0.1f, 0.8f).sound(SoundType.GRASS));
    public static final Block FRAMED_PAPER_BLOCK = registerOf("framed_paper_block", create().mapColor(MapColor.QUARTZ).instrument(NoteBlockInstrument.BASS).strength(0.1f, 0.8f).sound(SoundType.WOOD).ignitedByLava());
    public static final Block PAPER_WALL = woodenPane("paper_wall");
    public static final Block PAPER_DOOR = woodenDoor("paper_door", 0.1f, 0.8f, SoundType.WOOD, MapColor.QUARTZ, BlockSetType.OAK);
    public static final Block PAPER_TRAPDOOR = woodenTrapdoor("paper_trapdoor", 0.1f, 0.8f, SoundType.WOOD, MapColor.QUARTZ, BlockSetType.OAK);
    public static final Block PAPER_LAMP = registerOf("paper_lamp", PaperLampBlock::new, create().mapColor(MapColor.QUARTZ).strength(0.1f, 0.8f).sound(SoundType.GRASS).lightLevel((state) -> 15).instrument(NoteBlockInstrument.BASS));

    // Redstone Lamps
    public static final StainedBlockBundle STAINED_REDSTONE_LAMP = StainedBlockBundle.of("redstone_lamp", (id, color) -> BlockFactory.redstoneLamp(id, BlockMaps.COLOR_MAP.get(color)));
    public static final Block REDSTONE_LAMP_LIT = litRedstoneLamp("redstone_lamp_lit", Blocks.REDSTONE_LAMP);
    public static final StainedBlockBundle STAINED_REDSTONE_LAMP_LIT = StainedBlockBundle.of("redstone_lamp_lit", STAINED_REDSTONE_LAMP.colorMap(), BlockFactory::litRedstoneLamp);
    public static final Block RAINBOW_LAMP = redstoneLamp("rainbow_lamp", MapColor.TERRACOTTA_ORANGE);
    public static final Block RAINBOW_LAMP_LIT = litRedstoneLamp("rainbow_lamp_lit", RAINBOW_LAMP);

    // Lantern Blocks
    public static final Block LANTERN_BLOCK = registerCopy("lantern_block", Blocks.LANTERN, properties -> properties.strength(0.3F, 0.3F).pushReaction(PushReaction.NORMAL));
    public static final Block SOUL_LANTERN_BLOCK = registerCopy("soul_lantern_block", Blocks.SOUL_LANTERN, properties -> properties.strength(0.3F, 0.3F).pushReaction(PushReaction.NORMAL));
    public static final Block AMETHYST_LANTERN = registerCopy("amethyst_lantern", LanternBlock::new, Blocks.LANTERN, properties -> properties.strength(0.3F, 0.3F));
    public static final Block AMETHYST_LANTERN_BLOCK = registerCopy("amethyst_lantern_block", Blocks.LANTERN, properties -> properties.strength(0.3F, 0.3F).pushReaction(PushReaction.NORMAL));
    public static final Block REDSTONE_LANTERN = registerCopy("redstone_lantern", RedstoneLantern::new, Blocks.LANTERN, properties -> properties.strength(0.3F, 0.3F).lightLevel((state) -> 7));
    public static final Block REDSTONE_LANTERN_BLOCK = registerCopy("redstone_lantern_block", PoweredBlock::new, REDSTONE_LANTERN, properties -> properties.strength(0.3F, 0.3F).lightLevel((state) -> 7).pushReaction(PushReaction.NORMAL));
    public static final Block SOUL_O_LANTERN = registerCopy("soul_o_lantern", CarvedPumpkinBlock::new, Blocks.JACK_O_LANTERN, properties -> properties.lightLevel((state) -> 10));
    public static final Block COPPER_JACK_O_LANTERN = registerCopy("copper_jack_o_lantern", CarvedPumpkinBlock::new, Blocks.JACK_O_LANTERN);
    public static final Block REDSTONE_O_LANTERN = registerCopy("redstone_o_lantern", RedstonePumpkinBlock::new, Blocks.JACK_O_LANTERN, properties -> properties.lightLevel((state) -> 7));
    public static final Block AMETHYST_LAMP = registerCopy("amethyst_lamp", AmethystLampBlock::new, Blocks.AMETHYST_BLOCK);

    // Pressure Plates
    public static final Block BLUESTONE_PRESSURE_PLATE = stonePressurePlate(BlockusBlocks.BLUESTONE.block());
    public static final Block VIRIDITE_PRESSURE_PLATE = stonePressurePlate(BlockusBlocks.VIRIDITE.block());
    public static final Block POLISHED_NETHERRACK_PRESSURE_PLATE = stonePressurePlate(BlockusBlocks.POLISHED_NETHERRACK.block());
    public static final Block POLISHED_SCULK_PRESSURE_PLATE = stonePressurePlate(BlockusBlocks.POLISHED_SCULK.block());
    public static final Block OBSIDIAN_PRESSURE_PLATE = registerOf("obsidian_pressure_plate", ObsidianPressurePlateBlock::new, pressurePlateButtonProperties(Blocks.OBSIDIAN));

    // Buttons
    public static final Block BLUESTONE_BUTTON = stoneButton(BlockusBlocks.BLUESTONE.block());
    public static final Block VIRIDITE_BUTTON = stoneButton(BlockusBlocks.VIRIDITE.block());
    public static final Block POLISHED_NETHERRACK_BUTTON = stoneButton(BlockusBlocks.POLISHED_NETHERRACK.block());
    public static final Block POLISHED_SCULK_BUTTON = stoneButton(BlockusBlocks.POLISHED_SCULK.block());

    // Special / Other
    public static final Block LARGE_FLOWER_POT = registerOf("large_flower_pot", properties -> new LargeFlowerPotBlock(Blocks.AIR, properties), largeFlowerPotProperties());
    public static final Block LEGACY_STONECUTTER = registerCopy("legacy_stonecutter", Blocks.STONECUTTER);
    public static final Block NETHER_STAR_BLOCK = registerNetherStarBlock("nether_stars_block", NetherStarBlock::new, create().mapColor(MapColor.QUARTZ).strength(5.0f, 6.0f).requiresCorrectToolForDrops());
    public static final Block STARS_BLOCK = registerOf("stars_block", create().mapColor(MapColor.COLOR_BLACK).strength(5.0f, 6.0f));
    public static final Block COMPANION_CUBE = registerOf("companion_cube", SimpleFallingBlock::new, create().mapColor(MapColor.METAL).strength(0.1F, 6.0F).sound(SoundType.STONE));
    public static final Block WEIGHT_STORAGE_CUBE = registerOf("weight_storage_cube", WeightStorageCubeBlock::new, create().mapColor(MapColor.METAL).strength(0.1f, 6.0f));
}

