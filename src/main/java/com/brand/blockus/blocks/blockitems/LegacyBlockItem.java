package com.brand.blockus.blocks.blockitems;

import com.brand.blockus.Blockus;
import net.minecraft.ChatFormatting;
import net.minecraft.Util;
import net.minecraft.network.chat.CommonComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import org.jetbrains.annotations.Nullable;

import java.util.List;

public class LegacyBlockItem extends BlockItem {
    private final String version;

    public LegacyBlockItem(Block block, Properties properties, String version) {
        super(block, properties);
        this.version = version;
    }

    @Override
    public void appendHoverText(ItemStack stack, @Nullable Level world, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable(Util.makeDescriptionId("blockitem", Blockus.id("legacy"))).withStyle(ChatFormatting.LIGHT_PURPLE));
        tooltip.add(CommonComponents.EMPTY);
        tooltip.add(Component.literal(version).withStyle(ChatFormatting.ITALIC).withStyle(ChatFormatting.GRAY));
    }
}
