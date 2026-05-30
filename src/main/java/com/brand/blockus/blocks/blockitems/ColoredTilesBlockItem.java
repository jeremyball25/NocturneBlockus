package com.brand.blockus.blocks.blockitems;

import com.brand.blockus.blocks.base.ColoredTilesBlock;
import net.minecraft.ChatFormatting;
import net.minecraft.Util;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import org.jetbrains.annotations.Nullable;

import java.util.List;

public class ColoredTilesBlockItem extends BlockItem {

    public ColoredTilesBlockItem(Block block, Properties properties) {
        super(block, properties);
    }

    @Override
    public void appendHoverText(ItemStack stack, @Nullable Level world, List<Component> tooltip, TooltipFlag flag) {
        if (this.getBlock() instanceof ColoredTilesBlock coloredTilesBlock) {
            tooltip.add(Component.translatable(Util.makeDescriptionId("color", ResourceLocation.tryParse(ColoredTilesBlock.getColor(coloredTilesBlock.tile1))))
                .withStyle(ChatFormatting.GRAY)
                .append(" & ")
                .append(Component.translatable(Util.makeDescriptionId("color", ResourceLocation.tryParse(ColoredTilesBlock.getColor(coloredTilesBlock.tile2))))
                    .withStyle(ChatFormatting.GRAY)));
        }
    }
}
