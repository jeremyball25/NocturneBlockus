package com.brand.blockus.blocks.base;

import com.brand.blockus.registry.content.BlockusBlocks;
import com.google.common.collect.Maps;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.stats.Stats;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelAccessor;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.gameevent.GameEvent;
import net.minecraft.world.level.pathfinder.PathComputationType;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

import java.util.Map;

public class LargeFlowerPotBlock extends Block {
    private static final Map<Block, Block> CONTENT_TO_POTTED = Maps.newHashMap();
    protected static final VoxelShape SHAPE = Block.box(1.0, 0.0, 1.0, 15.0, 10.0, 15.0);
    private final Block content;

    public LargeFlowerPotBlock(Block content, BlockBehaviour.Properties properties) {
        super(properties);
        this.content = content;
        CONTENT_TO_POTTED.put(content, this);
    }

    public VoxelShape getShape(BlockState state, BlockGetter world, BlockPos pos, CollisionContext context) {
        return SHAPE;
    }

    @Override
    public InteractionResult use(BlockState state, Level world, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        ItemStack stack = player.getItemInHand(hand);
        Item var10 = stack.getItem();
        Block potted = Blocks.AIR;
        if (var10 instanceof BlockItem blockItem) {
            potted = CONTENT_TO_POTTED.getOrDefault(blockItem.getBlock(), Blocks.AIR);
        }

        BlockState newState = potted.defaultBlockState();
        if (!newState.isAir()) {
            if (!this.isEmpty()) return InteractionResult.CONSUME;
            world.setBlock(pos, newState, 3);
            world.gameEvent(player, GameEvent.BLOCK_CHANGE, pos);
            player.awardStat(Stats.POT_FLOWER);
            stack.shrink(1);
            return InteractionResult.sidedSuccess(world.isClientSide);
        } else {
            if (this.isEmpty()) return InteractionResult.PASS;
            ItemStack itemStack = new ItemStack(this.content);
            if (!player.addItem(itemStack)) player.drop(itemStack, false);
            world.setBlock(pos, BlockusBlocks.LARGE_FLOWER_POT.defaultBlockState(), 3);
            world.gameEvent(player, GameEvent.BLOCK_CHANGE, pos);
            return InteractionResult.sidedSuccess(world.isClientSide);
        }
    }

    public ItemStack getCloneItemStack(BlockGetter world, BlockPos pos, BlockState state) {
        return this.isEmpty() ? super.getCloneItemStack(world, pos, state) : new ItemStack(this.content);
    }

    private boolean isEmpty() {
        return this.content == Blocks.AIR;
    }

    public BlockState updateShape(BlockState state, Direction direction, BlockState neighborState, LevelAccessor world, BlockPos pos, BlockPos neighborPos) {
        return direction == Direction.DOWN && !state.canSurvive(world, pos) ? Blocks.AIR.defaultBlockState() : super.updateShape(state, direction, neighborState, world, pos, neighborPos);
    }

    public Block getContent() {
        return this.content;
    }

    protected boolean isPathfindable(BlockState state, PathComputationType type) {
        return false;
    }
}
